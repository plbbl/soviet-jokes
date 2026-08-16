# Soviet Jokes

把新闻事实改写成有出处的苏联笑话。

这个 skill 先核对新闻，再从内置语料库中检索匹配的经典骨架，最后完成一条带来源、带边界说明的讽刺改写。它适合处理：

- 公司声明、产品发布与路线图
- 安全、开放、增长与排队之间的矛盾
- 官方公告、媒体叙事与现场事实的落差
- Radio Yerevan 式问答、委员会逻辑、五年计划、短缺排队和火车驶向未来等结构

## 目录

- `SKILL.md`：工作流、事实核验、安全与版权边界
- `references/corpus/`：281 条双语语料与来源状态
- `references/patterns.md`：可复用的笑话骨架
- `scripts/select_references.py`：按新闻矛盾检索候选参考
- `agents/openai.yaml`：skill 的显示信息与默认提示

## 使用检索器

```bash
python3 scripts/select_references.py \
  --query "路线图 发布 安全 排队" \
  --theme release --theme safety --n 5
```

输出中的 `id`、`status` 和 `source` 应保留到最终工作稿中。语料中的英文和中文多数是译写或压缩转述，不应被当作某个出版物的逐字版本。

## 核心原则

1. 事实来源与笑话骨架分开标注。
2. 讽刺改写不冒充当事人原话。
3. 保留结构与反转，不整段复制长篇历史笑话。
4. 对性、创伤、暴力和刻板印象材料降权并加敏感度标记。
5. 不把未经证实的动机、犯罪或引语写成事实。

## 一句话

新闻有出处，笑话有骨架，反转有证据。

来源与版权说明见 [`references/corpus/sources.md`](references/corpus/sources.md)。本仓库未声明额外开源许可证；使用前请同时遵守各来源页面的许可与归因要求。
