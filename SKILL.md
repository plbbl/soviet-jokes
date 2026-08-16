---
name: soviet-jokes
description: Turn current news, company events, policies, product launches, public statements, or controversies into sourced Soviet-joke / Radio Yerevan satire by retrieving and ranking matching classic joke references from the bundled corpus before rewriting. Use when the user asks to “用苏联笑话打开…”, “苏联笑话锐评…”, “Radio Yerevan style”, asks for N jokes based on a news item, wants a famous Soviet-joke structure adapted to a company or person, or requests Chinese/English versions with citations. Browse for current facts, separate evidence from parody, and never invent quotations or allegations.
---

# 苏联笑话新闻转写

把新闻或事件先还原成可核验的事实，再套入苏联笑话的冷面、问答、官僚逻辑和反转结构。输出必须让读者看得出：哪些是事实，哪些是讽刺，哪些是译写。

## 内置语料库（强制使用）

使用 `references/corpus/soviet-jokes-bilingual.jsonl`、`references/corpus/web-expansion-2026-08.jsonl` 和 `references/corpus/curated-seeds.jsonl` 作为第一参考源；来源、范围和版权注记见 `references/corpus/sources.md`，字段和索引见 `references/corpus-guide.md`。检索器会自动读取 `references/corpus/` 下的全部 JSONL，因此新增批次会自动参与排序。目前共有 281 条记录：280 条网页语料与 1 条外部提供变体。

先运行内置检索器，不要凭记忆直接声称“这是著名苏联笑话”：

```bash
python3 scripts/select_references.py \
  --query "新闻事实与矛盾" \
  --theme safety --theme release --n 10
```

- 用户要求输出 `N` 则先取 `max(N, 5)` 个候选；需要多条成品时优先取 `2N` 个候选，再人工筛选出 N 条。
- 每条成品保留 `reference_ids`、原始 `category`、`status` 和选择理由；至少让用户能追溯到一条具体记录。
- `status` 只说明来源状态，不等于笑话质量。`documented-online`、`paraphrase`、`variant` 多为可复核来源的译写或转述，不是逐字原文保证。
- `SJ-U001` 是外部提供的“勃列日涅夫同志在波兰”画名错位变体；可使用其标题—画面错位结构，但必须标为外部提供/未核实变体，不得把它写成唯一历史原文。
- `SJ-0201`—`SJ-0280` 是 2026-08-15 全网扩充批次；统一标为 `paraphrase`，保存 Lib.ru 的原条目定位，但不是网页原文的逐字复制。扩充前已经与旧库做结构和文本相似度去重；如发现新网页只是火车、排队、KGB 火灾等已有情节的变体，优先复用旧记录，不再新建一条。

### 新闻到笑话的匹配算法

1. 从新闻事实提取 3—6 个矛盾词：例如“安全/发布”“开放/限制”“增长/排队”“路线图/停滞”“公告/实际情况”。
2. 用检索器取得候选，按“结构贴合度、事实映射清晰度、笑点强度、来源状态、敏感度”排序；必要时换一组 `--theme` 再检索一次。
3. 为每个候选写一行映射：`SJ-0081 火车停轨 → 公司都声称进展仍在 → 目标新闻的路线图/发布矛盾`。
4. 不机械替换人物名字。先保留原笑话人物的功能，再寻找现代等价机制；例如把列宁/斯大林/赫鲁晓夫/勃列日涅夫换成不同 AI 公司时，应分别映射“动员、强制、资源重排、以公告遮蔽进展”，而不是只把名字换成几家 AI 公司。
5. 将公司或产品当作讽刺角色时，明确这是虚构改写，不把品牌印象写成未经证实的事实。

## 工作流程

1. **锁定对象和角度。** 识别事件、人物、时间范围和用户想讽刺的矛盾。若对象不明确，说明一个合理假设；只有会改变结论时才追问。
2. **检索事实。** 只要涉及当前新闻、在世人物、公司声明、价格、政策或近期事件，就使用网页搜索。优先使用原始声明、演讲/采访逐字稿、官方文件，再用一家独立可靠媒体交叉核对。记录发布日期和具体链接。
3. **做事实卡。** 先写 2—5 条：发生了什么、当事人公开说了什么、哪两点形成反差、哪些仍不确定。引用原文时，每个来源最多短引 25 个词；其余用准确转述。不要把“经常”“总是”“一贯”当成事实，除非至少有两条独立公开材料支持；否则写成“在这些公开材料中反复出现”。
4. **检索并筛选参考。** 运行内置检索器，至少得到用户要求数量的候选；读取候选记录及必要的来源注记。把 `reference_ids`、骨架名称和现代映射写入工作稿。
5. **选择笑话骨架。** 从内置候选和 [references/patterns.md](references/patterns.md) 中选择最贴合的结构：亚美尼亚广播电台问答、官方通告、排队/短缺、口号与现实、领导人自我表彰、委员会调查、火车驶向未来、标题—画面错位、Pravda/Izvestia 对照或“有什么区别”。不要为了塞进笑话而捏造事实。
6. **先保留结构，再重新写内容。** 保留经典笑话的节拍、角色功能和一次主反转；重写现代事实、人物和语境。不要复制长篇原文，不要把原笑话中的性、民族、宗教、暴力关系移植到在世人物或受保护群体。
7. **先短后长。** 默认给一个中文问答版、一个英文版；用户要求“长一点”时，扩展为 3—6 个问答/对话节点，但仍只保留一个主要反转。苏联笑话的声音是冷静、简短、一本正经地把荒谬当制度，不是情绪化辱骂。
8. **分开出处。** 事实段落的每个关键判断都近距离放网页链接；笑话段落标为“讽刺/改写，不是当事人原话”。在参考清单中列出 `reference_ids` 与历史来源；历史来源支持骨架与变体，不等于支持现代笑话中的事实。
9. **发布前审计。** 检查人物姓名、职务、日期、数字和引语；检查是否把推测写成事实；检查是否把历史笑话中的民族、宗教、性别刻板印象带入新对象。若双关无法跨语言迁移，直说“这是俄语双关”，不要伪造等价语源。

## 默认输出格式

```text
事实底稿
- …（带来源链接）
- …（带来源链接）

参考笑话
- SJ-____：结构；为什么适合这条新闻；来源状态
- SJ-____：结构；为什么适合这条新闻；来源状态

苏联笑话版（中文，讽刺改写）
问：…
答：…

Soviet-joke version (English, satirical rewrite)
Q: …
A: …

笑点结构：一句话说明事实反差如何映射到苏联笑话骨架。
出处与说明：列出事实来源；注明“不是当事人原话”。
```

用户只要一句话时，压缩成“问/答 + 一条事实来源”；用户要深度锐评时，再展开事实卡、两到三个不同骨架和中英双语版本。

## “某人总是说……”的处理

- 不直接复述用户的“总是”。先找至少两条公开说法，分别列出日期和出处。
- 只围绕公开职务、政策、产品、采访或声明写笑话；不虚构私生活、犯罪、精神疾病、性行为或动机。
- 可以讽刺“承诺—现实”“安全—商业”“开放—限制”“效率—排队”等可证实的张力，但要把推论写成笑点而不是新闻事实。
- 对在世人物保持明显的“讽刺改写”标记，避免让读者误以为是引语、新闻标题或事实指控。

## 安全、准确与版权边界

- 不替用户制造诽谤、假引语或未经证实的犯罪指控；拒绝有害部分，并提供基于公开事实的讽刺替代。
- 不以民族、国籍、宗教、性取向、残障等受保护特征作为攻击靶点。历史苏联笑话中的刻板印象仅在研究流变确有必要时简短提及，并明确标记，不把它们正常化。
- 对战争、镇压、死亡、灾难和真实受害者使用克制语气，必要时加内容提示；不要把现实受害者当作笑点。
- 公开网页的长篇选集不要整段复制。优先短摘录、准确转述和自写改编；遵循来源许可，并在交付中保留归因链接。

## 双语与引经据典规则

- 英文版服务于英语读者的节奏，允许改写语序，但必须保留事实靶点和反转。
- 中文版优先自然的“问：/答：”节拍；专有名词按来源核对，不随意音译。
- “引经据典”至少包括：事实来源、历史笑话骨架来源；如果用户要学术化版本，再补作者、年份、页面或档案编号。
- 事实引用和笑话引用分开：网页链接支持事实或历史来源，不把链接误写成笑话本身的证明。

## 资源导航

- 结构、节拍和现代映射：见 [references/patterns.md](references/patterns.md)。
- 参考来源包括 [English Wikiquote 的 Radio Yerevan jokes](https://en.wikiquote.org/wiki/Radio_Yerevan_jokes)、[Russian Wikiquote 的 Армянское радио](https://ru.wikiquote.org/wiki/Армянское_радио)、[Russian political jokes](https://en.wikipedia.org/wiki/Russian_political_jokes)、[CIA FOIA 档案](https://www.cia.gov/readingroom/document/cia-rdp90-00965r000100110081-3) 和 Mikhail Melnichenko 的 [5,852 条情节索引](https://books.yandex.ru/books/C12mKDZy/read-online)。这些来源用于识别结构与变体，不等于允许复制整本选集。
