# 苏联笑话双语首批语料：来源与范围

检索日期：2026-08-15（太平洋时间）。本批是可复核网页中的第一轮去重整理，不声称覆盖全部苏联口述笑话。

## 覆盖

- 主要覆盖 1950—1991 年的政治笑话、Radio Yerevan（亚美尼亚广播电台）问答、匮乏与排队、计划经济、宣传、审查、KGB/劳改、领导人、日常生活、丘帕耶夫（Чапаев）和施蒂尔利茨（Штирлиц）等循环。
- 每条保留英文版本（`en`）和中文版本（`zh`）；部分条目另保留俄文短句（`ru`）。英文/中文多数是译写或压缩转述，不应当当作某一出版物的逐字版本。
- `status`：`documented-online` 表示可在列出的网页中找到；`variant` 表示与另一条共享设置/笑点的流传变体；`paraphrase` 表示为版权和可读性作的准确转述。

## 主要来源

1. [Radio Yerevan jokes — English Wikiquote](https://en.wikiquote.org/wiki/Radio_Yerevan_jokes)：政治、匮乏、审查、日常和其他问答结构；页面内容采用 CC BY-SA，条目中的近引文与译写应与本文件一起归因于该页面。
2. [Армянское радио — Russian Wikiquote](https://ru.wikiquote.org/wiki/Армянское_радио)：俄文版本和补充问答；页面采用 CC BY-SA。
3. [Russian political jokes — Wikipedia](https://en.wikipedia.org/wiki/Russian_political_jokes)：早期苏联、古拉格、领导人、KGB、匮乏和计划经济条目；本文采用 CC BY-SA，本文尽量以短引文或译写呈现。
4. [Russian jokes — Wikipedia](https://en.wikipedia.org/wiki/Russian_jokes)：丘帕耶夫、动物寓言、酒、警察和俄语笑话类型的背景与短例；采用 CC BY-SA。
5. [CIA FOIA: Foreign Outlook: Intelligence Failures](https://www.cia.gov/readingroom/document/cia-rdp90-00965r000100110081-3)：1986 年公开文件中的俄语/苏联笑话短例。
6. [CIA archive report — The Moscow Times](https://www.themoscowtimes.com/2017/01/19/cia-declassifies-archive-of-soviet-jokes-in-english)：说明 2017 年公开的两页笑话文件及其中例子。
7. [CIA jokes — We Are The Mighty](https://www.wearethemighty.com/popular/the-cia-just-declassified-these-11-russian-jokes-about-the-soviet-union/) 和 [俄文转述 — WAS](https://was.media/ru/microformats/sovetskie-anekdoty-dlja-cru/)：Gorbachev、KGB、边境和改造等条目；这里以短引或译写使用。
8. [Советский анекдот: указатель сюжетов — Misha Melnichenko](https://books.yandex.ru/books/C12mKDZy/read-online) 与 [可检索镜像](https://www.universalinternetlibrary.ru/book/102253/chitat_knigu.shtml)：5852 个笑话情节条目的学术索引；用于发现主题、变体、年代和来源线索，不复制整本书。
9. [Factroom: Советские анекдоты](https://www.factroom.ru/anekdoty/sovetskie-anekdoty) 及其单篇页面：用于补充俄文网络流传版本；相关条目采取转述并保留链接。
10. [Radio Yerevan Jokes — Armenian Institute](https://www.armenianinstitute.org.uk/viewstext/radio-yerevan)：提供 chaos、边缘/悬崖、音乐四重奏、赫鲁晓夫和资本主义/社会主义等英文短例。
11. [Nothing in the Shops, but Jokes Aplenty — The Moscow Times](https://www.themoscowtimes.com/2017/01/27/nothing-in-the-shops-but-jokes-aplenty-cia-declassifies-archive-of-soviet-folk-humor-a56962/pdf)：CIA 两页档案的背景、手套/手纸、Radek 和法官笑话；本批均为短转述。
12. [Jokes in Soviet Estonia — Folklore.ee](https://www.folklore.ee/~kriku/TRANSPORT/KrikmannSovEst.pdf)：关于俄语笑话跨语言传播、双关语不可直译和地方变体的研究背景。
13. [1001 избранный советский политический анекдот — Lib.ru](https://lib.ru/ANEKDOTY/anec1001.txt)：本轮扩充的主要发现源，包含按主题编排的 1001 个俄文政治笑话情节；新增记录只保留条目编号并作双语译写，不复制该网页的长段落。

## 2026-08-15 扩充批次

- 本轮先把现有 201 条记录与候选来源做关键词、结构和语义相似度检查，再从公开网页中挑选 80 条新增情节，写入 `web-expansion-2026-08.jsonl`，编号 `SJ-0201`—`SJ-0280`。
- 候选检索覆盖 English/Russian Wikiquote、Russian political jokes、CIA 解密笑话页面、VATNIKSTAN、Melnichenko 情节索引以及 Lib.ru 的 1001 条选集；CIA、Wikiquote 和 VATNIKSTAN 中与首批库重合的常见火车、排队、边境、KGB 火灾和戈尔巴乔夫笑话没有再次入库。
- 新增记录的 `status` 统一为 `paraphrase`：保留情节骨架、反转和来源定位，中文/英文是自写译述，不声称是某个版本的逐字原文。
- 去重结果：全库 281 条记录、281 个唯一 ID；新增批次 80 条、80 个不同 Lib.ru 条目；与旧库的英文归一化文本相似度检查没有达到高相似度阈值的记录。

## 研究注记

- “苏联笑话”是跨地区口述民俗；同一情节常在苏联、东欧、移民社群和后苏联网络中改换人物、城市、年代。重复出现不等于独立来源。
- 民族/地域刻板印象、性笑话、创伤和暴力笑话只在有助于研究循环结构时保留，并在 `sensitivity` 中标注；不把它们当作现实事实或价值判断。外部提供的变体也必须保持来源状态，不得包装成唯一历史原文。
- 末尾继续扩展时，优先从索引中的稀疏主题和可定位的近一手来源补录，再做俄文文本去重，而不是盲目复制网络“全集”。
