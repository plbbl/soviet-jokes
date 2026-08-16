#!/usr/bin/env python3
"""Select Soviet-joke reference records for a news-to-satire rewrite.

This is a lightweight retrieval aid, not an automatic joke generator. It loads
the bundled JSONL corpus, expands common news themes into Soviet-joke motifs,
scores records, and applies a small category-diversity penalty so a request for
N references does not return N near-identical queue jokes.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any


DEFAULT_CORPUS_DIR = Path(__file__).resolve().parents[1] / "references" / "corpus"
WORD_RE = re.compile(r"[a-z0-9][a-z0-9_-]*", re.IGNORECASE)
HAN_RE = re.compile(r"[\u3400-\u9fff]+")


# Modern-news language -> motifs likely to produce a recognisable Soviet joke.
# Keep this deliberately small and transparent; the final choice remains human.
THEME_EXPANSIONS: dict[str, tuple[str, ...]] = {
    "safety": ("安全", "风险", "护栏", "评估", "委员会", "机密", "security", "risk", "guardrail", "evaluation"),
    "security": ("安全", "风险", "护栏", "评估", "委员会", "机密", "security", "risk", "guardrail"),
    "release": ("发布", "上线", "模型", "短缺", "排队", "菜单", "release", "launch", "queue", "shortage", "menu"),
    "availability": ("可用", "配额", "排队", "短缺", "菜单", "available", "quota", "queue", "shortage", "menu"),
    "roadmap": ("未来", "计划", "五年", "火车", "路线图", "future", "plan", "five-year", "train", "roadmap"),
    "agi": ("未来", "计划", "火车", "混沌", "future", "plan", "train", "chaos"),
    "compute": ("短缺", "排队", "资源", "工业", "配额", "shortage", "queue", "industry", "quota"),
    "open": ("开放", "自由", "区别", "资本主义", "社会主义", "open", "freedom", "difference", "capitalism", "socialism"),
    "ipo": ("彩票", "奖章", "领导", "统计", "lottery", "medal", "leader", "statistics"),
    "awards": ("奖章", "勋章", "领导", "表彰", "medal", "leader", "award"),
    "policy": ("公告", "真理", "消息", "宣传", "通告", "official", "truth", "news", "announcement"),
    "watermark": ("公告", "消息", "来源", "宣传", "media", "news", "official"),
    "media": ("报纸", "广播", "电视", "记者", "新闻", "newspaper", "radio", "television", "journalist", "news"),
    "research": ("研究", "实验", "科学", "实验室", "research", "science", "laboratory", "lab"),
    "metrics": ("统计", "排名", "指标", "数据", "statistics", "ranking", "metric", "benchmark", "score"),
    "organization": ("委员会", "部门", "机构", "组织", "committee", "department", "institute", "organization"),
    "forecast": ("预测", "明年", "未来", "时间表", "forecast", "projection", "next year", "timeline"),
    "technology": ("技术", "术语", "实验室", "technology", "technical", "jargon", "research"),
    "poland": ("波兰", "poland", "画", "painting", "title"),
    "train": ("火车", "铁轨", "未来", "train", "rail", "future"),
}

STATUS_BONUS = {
    "documented-online": 2.0,
    "paraphrase": 1.5,
    "variant": 1.0,
    "user-provided-variant": 0.5,
    "oral": 0.0,
    "reconstructed": 0.0,
    "generated": -4.0,
}

# Prefer neutral, political, media and technical structures when several
# candidates match. Sensitive historical material remains searchable, but it
# should not win by default for a modern company/news rewrite.
SENSITIVITY_PENALTY = {
    "none": 0.0,
    "political": 0.0,
    "shortage": 0.0,
    "media": 0.0,
    "bureaucracy": -0.25,
    "technology": 0.0,
    "alcohol": -0.5,
    "trauma": -3.0,
    "sexual": -4.0,
    "stereotype": -4.0,
}


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).lower().replace("ё", "е")
    return re.sub(r"\s+", " ", value).strip()


def terms(value: str) -> set[str]:
    """Return useful English words and Chinese chunks/ngrams."""
    value = normalize(value)
    result = set(WORD_RE.findall(value))
    for chunk in HAN_RE.findall(value):
        result.add(chunk)
        for size in (2, 3, 4):
            if len(chunk) < size:
                continue
            result.update(chunk[index : index + size] for index in range(len(chunk) - size + 1))
    return {item for item in result if len(item) > 1 or item in {"ai", "q"}}


def load_records(corpus_dir: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for path in sorted(corpus_dir.glob("*.jsonl")):
        with path.open("r", encoding="utf-8") as handle:
            for line_number, raw in enumerate(handle, start=1):
                if not raw.strip():
                    continue
                try:
                    record = json.loads(raw)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"{path}:{line_number}: invalid JSON: {exc.msg}") from exc
                if not isinstance(record, dict) or not record.get("id"):
                    raise ValueError(f"{path}:{line_number}: each record needs an id")
                record["_file"] = path.name
                records.append(record)
    if not records:
        raise ValueError(f"no JSONL records found in {corpus_dir}")
    return records


def expanded_query(query: str, themes: list[str]) -> set[str]:
    raw = normalize(" ".join([query, *themes]))
    raw_terms = terms(raw)
    expanded = set(raw_terms)
    for label, additions in THEME_EXPANSIONS.items():
        # Match English labels as whole tokens so "open" does not fire on
        # "OpenAI"; Chinese phrases are already represented in raw_terms.
        triggers = (label, *additions[:4])
        if any(normalize(trigger) in raw_terms for trigger in triggers):
            expanded.update(additions)
    return {normalize(item) for item in expanded if normalize(item)}


def score_record(record: dict[str, Any], query_terms: set[str]) -> float:
    category = normalize(str(record.get("category", "")))
    zh = normalize(str(record.get("zh", "")))
    en = normalize(str(record.get("en", "")))
    source = normalize(str(record.get("source", "")))
    score = STATUS_BONUS.get(str(record.get("status", "")), 0.0)
    score += SENSITIVITY_PENALTY.get(str(record.get("sensitivity", "")), 0.0)
    for term in query_terms:
        if term in category:
            score += 8.0
        if term in zh:
            score += 3.0
        if term in en:
            score += 2.5
        if term in source:
            score += 0.25
    if category.startswith("radio yerevan"):
        score += 0.25
    return round(score, 3)


def choose(records: list[dict[str, Any]], query_terms: set[str], count: int) -> list[dict[str, Any]]:
    scored = []
    for record in records:
        item = dict(record)
        item["score"] = score_record(record, query_terms)
        scored.append(item)

    selected: list[dict[str, Any]] = []
    category_counts: Counter[str] = Counter()
    remaining = scored[:]
    while remaining and len(selected) < count:
        best = max(
            remaining,
            key=lambda item: item["score"] - 1.5 * category_counts[item.get("category", "")],
        )
        remaining.remove(best)
        selected.append(best)
        category_counts[best.get("category", "")] += 1
    return selected


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Select Soviet-joke references for a news rewrite.")
    parser.add_argument("--query", required=True, help="News summary or contradiction to map")
    parser.add_argument("--theme", action="append", default=[], help="Optional motif label; repeatable")
    parser.add_argument("--n", type=int, default=5, help="Number of references to return")
    parser.add_argument("--corpus-dir", type=Path, default=DEFAULT_CORPUS_DIR)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.n < 1:
        print("error: --n must be positive", file=sys.stderr)
        return 2
    try:
        records = load_records(args.corpus_dir)
        query_terms = expanded_query(args.query, args.theme)
        selected = choose(records, query_terms, args.n)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        for item in selected:
            item.pop("_file", None)
        print(json.dumps(selected, ensure_ascii=False, indent=2))
        return 0

    print(f"query: {args.query}")
    print(f"themes: {', '.join(args.theme) if args.theme else '(auto)'}")
    print(f"selected: {len(selected)} of {len(records)} records\n")
    for index, item in enumerate(selected, start=1):
        print(f"{index}. {item['id']} | score={item['score']} | {item.get('category', '')} | {item.get('status', '')}")
        print(f"   {item.get('zh', '')}")
        print(f"   source: {item.get('source', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
