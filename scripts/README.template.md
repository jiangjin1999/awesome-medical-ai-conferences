# Awesome Medical AI Conferences [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> 顶会里的医学 / 医疗健康 AI 论文合集，按 **年份 → 会议 → 主题分类** 整理。

本仓库收录 2025–2026 年 20 个会议（ACL、IJCAI、ISMB、ICML、KDD、MICCAI、UAI、ICCV、ECCV、SDM、NeurIPS、EMNLP、BIBM、AAAI、CHI、ICRA、ICASSP、NAACL、CVPR、DASFAA）中与医学、临床、医疗健康和生物医学相关的论文，共 **{{TOTAL}}** 篇。每篇都链接到官方论文页或 DOI。

- **年份**：先 2026，后 2025。
- **会议**：同一年内按下表的截稿月份排序。
- **分类**：会议内按主题分组（报告生成、分割、计算病理、医学大模型、电子病历、脑机接口……），分组即该会议页面的目录。

## 目录

- [会议与截稿时间](#会议与截稿时间)
- [论文目录](#论文目录)
- [统计](#统计)
- [收录方法](#收录方法)
- [如何更新](#如何更新)
- [贡献](#贡献)

## 会议与截稿时间

月份按最新截稿时间排列：有 2027 年日期的按 2027 年的月份，没有的按 2026 年那一轮的月份，同月内按日期先后。ICCV 没有 2026 年和 2027 年的日期，仍按 2025 年那一届放在 3 月。

| 月份 | 2027 截稿 | 会议 | A/B | Track | 备注 |
| --- | --- | --- | --- | --- | --- |
| 1月 | 2027-01-04（commit 截止 03-15） | ACL | A | Clinical and Biomedical Applications | 经 ARR 投稿，一年多轮：ARR 2026 年 5 轮（1、3、5、8、10 月），2025 年 4 轮；ACL 的截止轮 2026 年起是 1 月（2025 年是 2 月）；更早轮次出评审后也可 commit；评审分区，2026 新增，ACL 2027 保留 |
| | 2027-01-11（摘要 01-04） | IJCAI | A | Special Track on AI and Health | 每年 1 轮；独立专轨，2026 新增，IJCAI 2027 保留；截稿同主会 |
| | 2027-01-14 | ISMB | B | Biomedical Informatics | 每年 1 轮（Proceedings）；评审分区；2027 年为 ISMB/ECCB 合办 |
| | 2027-01-22（摘要 01-14） | ICML | A | Application-Driven Machine Learning | 每年 1 轮；征稿主题，点名 healthcare；投稿分区 Applications->Health / Medicine 待核 |
| | 2027-01-25（摘要 01-18） | KDD | A | AI for Sciences Track: Biomedical Sciences | 一年 2 轮（1 月、7 月）；左侧是 KDD 2027 第二轮，往年在 2 月；第一轮 2026-07-26 已截；该 Track 2026 新增，KDD 2027 起两轮都收 |
| 2月 | 2027-02-25（摘要注册 02-11） | MICCAI | B | 整会医学，无需选 Track | 每年 1 轮；截稿按太平洋时间 |
| | 2027-02-26 | UAI | B | Applications: Healthcare | 每年 1 轮；征稿主题 |
| 3月 | 未公布（上届 2025-03-07） | ICCV | A | Medical and biological vision, cell microscopy | 双年会（奇数年），每届 1 轮；征稿主题；ICCV 2027 会期已定在 10 月 3–7 日 |
| | 2027 年无截稿（上一轮 2026-03-05） | ECCV | B | Medical and biological vision, cell microscopy | 双年会（偶数年），每届 1 轮；征稿主题；下届 ECCV 2028 |
| 4月 | 未公布（上一轮 2026-04-17） | SDM | B | Healthcare & bioinformatics | 每年 1 轮；征稿主题；2025 无截稿 |
| 5月 | 未公布（上一轮 2026-05-06） | NeurIPS | A | AI/ML for health and biotechnology | 每年 1 轮；征稿主题，2026 起单列 |
| | 未公布（上一轮 2026-05-25） | EMNLP | B | Clinical and Biomedical Applications | 经 ARR 投稿（轮次见 ACL）；EMNLP 的截止轮是 5 月，ARR 2027 年 1 月之后的轮次尚未列出；评审分区，2026 新增 |
| 7月 | 未公布（上一轮 2026-07-05） | BIBM | B | Biomedical and Health Informatics | 每年 1 轮；整会生物医学；2025 年是 8 月 |
| | 未公布（上一轮 2026-07-28） | AAAI | A | APP: Healthcare & Bioinformatics Applications；CV: Medical and Biological Imaging | 每年 1 轮；关键词分区；2025 年是 8 月 |
| 9月 | 未公布（上一轮 2026-09-10） | CHI | A | Health | 每年 1 轮（含 revise & resubmit）；Health 分委会只到 CHI 2026，CHI 2027 起取消分委会，改按 expertise areas 匹配审稿人 |
| | 未公布（上一轮 2026-09-15） | ICRA | B | Medical Robots and Systems；Surgical Robotics | 每年 1 轮；关键词分区 |
| | 未公布（上一轮 2026-09-23） | ICASSP | B | Biomedical Imaging & Signal Processing | 每年 1 轮；评审分区 |
| 10月 | 未公布（上一轮 2026-10-12） | NAACL | B | Clinical and Biomedical Applications | 经 ARR 投稿（轮次见 ACL）；上一轮是 NAACL 2027；2025 无截稿；评审分区 |
| 11月 | 未公布（上一轮 2026-11-16） | CVPR | A | Medical and biological vision, cell microscopy | 每年 1 轮；征稿主题 |
| | 未公布（上一轮 2026-11-25） | DASFAA | B | Bioinformatics and healthcare | 每年 1 轮；征稿主题；2025 年是 10 月；主题列表已重组，待核 |

## 论文目录

点击会议名进入该会议的论文页；下面一行是该会议的分类（即会议页的目录），数字是篇数。

{{TOC}}

## 统计

按会议（点击数字进入对应页面）：

{{STATS}}

按分类（两年合计）：

{{CATSTATS}}

## 收录方法

**数据来源**（只用会议官方页面和出版商元数据，每篇都能点回原文）：

| 会议 | 来源 |
| --- | --- |
| CVPR、ICCV | [CVF Open Access](https://openaccess.thecvf.com/) |
| MICCAI | [MICCAI Open Access](https://papers.miccai.org/) |
| ICML、UAI | [PMLR](https://proceedings.mlr.press/)（ICML v267 / v306，UAI v286 / v337） |
| NeurIPS | 2025：[NeurIPS Proceedings](https://papers.nips.cc/)；2026：[录用论文列表](https://neurips.cc/virtual/2026/papers.html) |
| IJCAI | [IJCAI Proceedings](https://www.ijcai.org/proceedings/2026/)（按 Track 分组） |
| ACL、EMNLP、NAACL | [ACL Anthology](https://aclanthology.org/) |
| AAAI、KDD、CHI、ICRA、ICASSP、BIBM、SDM、ISMB、DASFAA、ECCV 2026 | [Crossref](https://www.crossref.org/) 元数据，链接为 DOI |

**筛选规则**：

1. MICCAI 是整会医学，全部收录；IJCAI 2026 的 *AI and Health* 专轨也全部收录。
2. 其余会议按**论文标题**筛选：标题中出现医学、临床、医院、病人、疾病、医学影像（CT / MRI / 超声 / X 光 / 病理切片……）、器官与病种、电子病历、生理信号（ECG / EEG / PPG……）、脑机接口、心理健康、药物与治疗、基因组 / 组学 / 单细胞、公共卫生、手术与康复等词即收录（规则见 [`scripts/medfilter.py`](scripts/medfilter.py)）。
3. 去掉明显的误匹配，例如 *fault diagnosis*、*model surgery*、*treatment effect*（因果推断）、X 光安检等；个别误匹配的标题列在 [`data/exclude_titles.txt`](data/exclude_titles.txt)。

**收录范围**：ACL / EMNLP / NAACL 含主会（Long、Short）和 Findings；NeurIPS 含主会、Datasets & Benchmarks 和 Position 三个 track；AAAI 和 KDD 跳过 4 页及以下的条目（学生摘要、Demo、Workshop 总结等）；各会的 Workshop 论文不收录。非主会 track 的论文在标题后用 `标签` 注明，例如 `Findings`、`Datasets & Benchmarks`、`AI and Health`。

**分类规则**：每篇论文按标题归入一个主题（规则见 [`scripts/categorize.py`](scripts/categorize.py)），按顺序匹配、先中先得。领域类（报告生成、心理健康、手术、病理、电子病历……）排在方法类（分割、重建、多模态大模型……）前面。所以“用 LLM 做心理咨询”归入心理健康，“联邦学习做分割”归入分割。

**已知局限**：

- 只看标题。标题里没有医学词的医学论文会漏掉；也有少量边缘论文被收进来，例如通用的生存分析方法、DNA / RNA 序列建模。
- 分类靠规则，难免有分错的，欢迎指正。
- 2026 年 12 月召开的 BIBM 2026 论文集尚未上线，暂缺。

## 如何更新

```bash
bash scripts/fetch_open.sh          # 下载开放论文页面到 .cache/raw
python3 scripts/fetch_crossref.py   # 下载 Crossref 元数据到 .cache/crossref
python3 scripts/parse.py            # 解析成统一列表 .cache/all_papers.json
python3 scripts/build.py            # 筛选 -> data/papers.csv，并生成全部 Markdown
```

全部论文（年份、会议、分类、track、标题、链接）都在 [`data/papers.csv`](data/papers.csv)。直接改这个 CSV（比如改 `category` 列）后运行下面这条，就能只重新生成页面：

```bash
python3 scripts/build.py --render
```

## 贡献

欢迎提 Issue 或 PR：

- **漏收**：把标题加到 `data/include_titles.txt`。
- **误收**：把标题加到 `data/exclude_titles.txt`。
- **分错类**：改 `data/papers.csv` 里的 `category` 列。

改完运行 `python3 scripts/build.py`（有本地缓存时）或 `python3 scripts/build.py --render`。
