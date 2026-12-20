[首页](../README.md) / 收录方法

# 收录方法

## 数据来源

标题链接指向论文页或 DOI，部分全文可能需要订阅。

| 会议 | 来源 |
| --- | --- |
| CVPR、ICCV | [CVF Open Access](https://openaccess.thecvf.com/) |
| MICCAI | [MICCAI Open Access](https://papers.miccai.org/) |
| ICML、UAI | [PMLR](https://proceedings.mlr.press/)（ICML v267 / v306，UAI v286 / v337） |
| NeurIPS | 2025：[NeurIPS Proceedings](https://papers.nips.cc/)。2026：[录用论文列表](https://neurips.cc/virtual/2026/papers.html) |
| IJCAI | [IJCAI Proceedings](https://www.ijcai.org/proceedings/2026/)（按 Track 分组） |
| ACL、EMNLP、NAACL | [ACL Anthology](https://aclanthology.org/) |
| AAAI、KDD、CHI、ICRA、ICASSP、BIBM、SDM、ISMB、DASFAA、ECCV 2026 | [Crossref](https://www.crossref.org/) 元数据，链接为 DOI |

## 标题筛选

1. MICCAI 是整会医学，全部收录。IJCAI 2026 的 *AI and Health* 专轨也全部收录。
2. 其余会议按**论文标题**筛选：标题中出现医学、临床、医院、病人、疾病、医学影像（CT / MRI / 超声 / X 光 / 病理切片……）、器官与病种、电子病历、生理信号（ECG / EEG / PPG……）、脑机接口、心理健康、药物与治疗、基因组 / 组学 / 单细胞、公共卫生、手术与康复等词即收录（规则见 [`scripts/medfilter.py`](../scripts/medfilter.py)）。
3. 去掉明显的误匹配，例如 *fault diagnosis*、*model surgery*、*treatment effect*（因果推断）、X 光安检等。个别误匹配的标题列在 [`data/exclude_titles.txt`](../data/exclude_titles.txt)。

## 收录范围

ACL / EMNLP / NAACL 含主会（Long、Short）和 Findings。NeurIPS 含主会、Datasets & Benchmarks 和 Position 三个 track。AAAI 和 KDD 跳过 4 页及以下的条目（学生摘要、Demo、Workshop 总结等）。各会的 Workshop 论文不收录。非主会 track 的论文在标题后用 `标签` 注明，例如 `Findings`、`Datasets & Benchmarks`、`AI and Health`。

## 主题分类

每篇论文按标题归入一个主题（规则见 [`scripts/categorize.py`](../scripts/categorize.py)），按顺序匹配、先中先得。领域类（报告生成、心理健康、手术、病理、电子病历……）排在方法类（分割、重建、多模态大模型……）前面。例如，“用 LLM 做心理咨询”归入心理健康，“联邦学习做分割”归入分割。

## 论文概括与数据

[在线论文库](https://jiangjin1999.github.io/awesome-medical-ai-conferences/)按年份、会议和分类列出论文。点击标题进入论文页或 DOI。

- **一句话总结**根据具体论文的摘要单独撰写。**摘要概括**从英文摘要中自动选取并压缩研究方法或问题描述。无法提取合适语句时，**题意概括**仅依据标题整理，不表示已阅读全文。
- **提及的数据集**列出标题或摘要中识别到的名称，可能包括训练集、评测基准、比较对象及其他数据资源。**数据概况**补充模态、样本量等线索。自动提取可能漏项或混淆同名缩写，数量也可能只描述子集。**待核实**表示尚未提取到可用信息。
- 摘要来自上表列出的公开论文页、出版商、[OpenAlex](https://openalex.org/)、[Crossref](https://www.crossref.org/) 和 [Semantic Scholar](https://www.semanticscholar.org/)，按论文链接或 DOI 匹配。部分缺失的摘要由公开论文 PDF 和书目记录补充，例如 [PTSwin-Net 的摘要](https://eurekamag.com/research/112/868/112868272.php)。复现实验时请以论文正文及补充材料中对数据来源、划分和使用条件的说明为准。
- 如需更正，请提供论文链接、对应段落和建议修改的内容，见[参与维护](../CONTRIBUTING.md)。

## 已知局限

- 只看标题。标题里没有医学词的医学论文会漏掉。也有少量边缘论文被收进来，例如通用的生存分析方法、DNA / RNA 序列建模。
- 分类靠规则，难免有分错的，欢迎指正。
- 各年份缺失的会议及原因见[会议索引](../README.md#按会议浏览)。
