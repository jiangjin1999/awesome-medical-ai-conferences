# Awesome Medical AI Conferences [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> 顶会里的医学 / 医疗健康 AI 论文合集，按 **年份 → 会议 → 主题分类** 整理。

本仓库收录 2025–2026 年 20 个会议（ACL、IJCAI、ISMB、ICML、KDD、MICCAI、UAI、ICCV、ECCV、SDM、NeurIPS、EMNLP、BIBM、AAAI、CHI、ICRA、ICASSP、NAACL、CVPR、DASFAA）中与医学、临床、医疗健康和生物医学相关的论文，共 **7599** 篇。每篇都链接到官方论文页或 DOI。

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

### [2026](2026/README.md) · 3903 篇

- **[ACL 2026](2026/ACL.md)** (185)
  <br>[医学报告生成](2026/ACL.md#report) 12 · [心理健康与精神疾病](2026/ACL.md#mental) 45 · [手术、内镜与介入机器人](2026/ACL.md#surgery) 1 · [康复、假肢与辅助技术](2026/ACL.md#rehab) 1 · [脑解码、脑机接口与神经信号](2026/ACL.md#neuro) 1 · [生理信号与可穿戴健康](2026/ACL.md#signal) 4 · [公共卫生与流行病学](2026/ACL.md#publichealth) 2 · [药物发现、治疗与治疗规划](2026/ACL.md#drug) 4 · [基因组、组学与细胞生物学](2026/ACL.md#omics) 6 · [电子病历、临床预测与决策支持](2026/ACL.md#ehr) 14 · [图像合成、生成与数据增强](2026/ACL.md#synthesis) 5 · [医学视觉-语言与多模态大模型](2026/ACL.md#vlm) 15 · [医学大语言模型、智能体与推理](2026/ACL.md#llm) 59 · [临床与生物医学自然语言处理](2026/ACL.md#nlp) 7 · [基础模型与多模态表征学习](2026/ACL.md#foundation) 1 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/ACL.md#trust) 2 · [数据集与基准](2026/ACL.md#dataset) 3 · [以人为中心的健康与交互设计](2026/ACL.md#hci) 3
- **[IJCAI 2026](2026/IJCAI.md)** (105)
  <br>[医学报告生成](2026/IJCAI.md#report) 2 · [心理健康与精神疾病](2026/IJCAI.md#mental) 2 · [手术、内镜与介入机器人](2026/IJCAI.md#surgery) 3 · [脑解码、脑机接口与神经信号](2026/IJCAI.md#neuro) 7 · [生理信号与可穿戴健康](2026/IJCAI.md#signal) 5 · [计算病理](2026/IJCAI.md#pathology) 4 · [公共卫生与流行病学](2026/IJCAI.md#publichealth) 5 · [药物发现、治疗与治疗规划](2026/IJCAI.md#drug) 8 · [基因组、组学与细胞生物学](2026/IJCAI.md#omics) 11 · [电子病历、临床预测与决策支持](2026/IJCAI.md#ehr) 9 · [分割](2026/IJCAI.md#segmentation) 9 · [重建与图像增强](2026/IJCAI.md#reconstruction) 4 · [图像合成、生成与数据增强](2026/IJCAI.md#synthesis) 6 · [医学视觉-语言与多模态大模型](2026/IJCAI.md#vlm) 3 · [医学大语言模型、智能体与推理](2026/IJCAI.md#llm) 9 · [临床与生物医学自然语言处理](2026/IJCAI.md#nlp) 3 · [基础模型与多模态表征学习](2026/IJCAI.md#foundation) 2 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/IJCAI.md#trust) 7 · [数据集与基准](2026/IJCAI.md#dataset) 1 · [诊断、检测与分类](2026/IJCAI.md#diagnosis) 5
- **[ISMB 2026](2026/ISMB.md)** (38)
  <br>[药物发现、治疗与治疗规划](2026/ISMB.md#drug) 4 · [基因组、组学与细胞生物学](2026/ISMB.md#omics) 28 · [医学大语言模型、智能体与推理](2026/ISMB.md#llm) 2 · [临床与生物医学自然语言处理](2026/ISMB.md#nlp) 1 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/ISMB.md#trust) 1 · [诊断、检测与分类](2026/ISMB.md#diagnosis) 2
- **[ICML 2026](2026/ICML.md)** (204)
  <br>[医学报告生成](2026/ICML.md#report) 2 · [心理健康与精神疾病](2026/ICML.md#mental) 4 · [手术、内镜与介入机器人](2026/ICML.md#surgery) 6 · [康复、假肢与辅助技术](2026/ICML.md#rehab) 1 · [脑解码、脑机接口与神经信号](2026/ICML.md#neuro) 25 · [生理信号与可穿戴健康](2026/ICML.md#signal) 14 · [计算病理](2026/ICML.md#pathology) 9 · [公共卫生与流行病学](2026/ICML.md#publichealth) 6 · [药物发现、治疗与治疗规划](2026/ICML.md#drug) 13 · [基因组、组学与细胞生物学](2026/ICML.md#omics) 47 · [电子病历、临床预测与决策支持](2026/ICML.md#ehr) 21 · [分割](2026/ICML.md#segmentation) 6 · [重建与图像增强](2026/ICML.md#reconstruction) 5 · [图像合成、生成与数据增强](2026/ICML.md#synthesis) 2 · [医学视觉-语言与多模态大模型](2026/ICML.md#vlm) 6 · [医学大语言模型、智能体与推理](2026/ICML.md#llm) 19 · [基础模型与多模态表征学习](2026/ICML.md#foundation) 5 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/ICML.md#trust) 5 · [数据集与基准](2026/ICML.md#dataset) 3 · [形状建模、图谱与数字孪生](2026/ICML.md#shape) 1 · [诊断、检测与分类](2026/ICML.md#diagnosis) 4
- **[KDD 2026](2026/KDD.md)** (110)
  <br>[心理健康与精神疾病](2026/KDD.md#mental) 5 · [脑解码、脑机接口与神经信号](2026/KDD.md#neuro) 8 · [生理信号与可穿戴健康](2026/KDD.md#signal) 8 · [计算病理](2026/KDD.md#pathology) 3 · [公共卫生与流行病学](2026/KDD.md#publichealth) 5 · [药物发现、治疗与治疗规划](2026/KDD.md#drug) 18 · [基因组、组学与细胞生物学](2026/KDD.md#omics) 27 · [电子病历、临床预测与决策支持](2026/KDD.md#ehr) 14 · [医学视觉-语言与多模态大模型](2026/KDD.md#vlm) 5 · [医学大语言模型、智能体与推理](2026/KDD.md#llm) 8 · [临床与生物医学自然语言处理](2026/KDD.md#nlp) 2 · [基础模型与多模态表征学习](2026/KDD.md#foundation) 2 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/KDD.md#trust) 2 · [数据集与基准](2026/KDD.md#dataset) 1 · [形状建模、图谱与数字孪生](2026/KDD.md#shape) 1 · [以人为中心的健康与交互设计](2026/KDD.md#hci) 1
- **[MICCAI 2026](2026/MICCAI.md)** (1165)
  <br>[医学报告生成](2026/MICCAI.md#report) 42 · [心理健康与精神疾病](2026/MICCAI.md#mental) 9 · [手术、内镜与介入机器人](2026/MICCAI.md#surgery) 99 · [康复、假肢与辅助技术](2026/MICCAI.md#rehab) 1 · [脑解码、脑机接口与神经信号](2026/MICCAI.md#neuro) 56 · [生理信号与可穿戴健康](2026/MICCAI.md#signal) 18 · [计算病理](2026/MICCAI.md#pathology) 90 · [公共卫生与流行病学](2026/MICCAI.md#publichealth) 2 · [药物发现、治疗与治疗规划](2026/MICCAI.md#drug) 8 · [基因组、组学与细胞生物学](2026/MICCAI.md#omics) 20 · [电子病历、临床预测与决策支持](2026/MICCAI.md#ehr) 42 · [分割](2026/MICCAI.md#segmentation) 210 · [配准](2026/MICCAI.md#registration) 16 · [重建与图像增强](2026/MICCAI.md#reconstruction) 87 · [图像合成、生成与数据增强](2026/MICCAI.md#synthesis) 79 · [医学视觉-语言与多模态大模型](2026/MICCAI.md#vlm) 46 · [医学大语言模型、智能体与推理](2026/MICCAI.md#llm) 51 · [临床与生物医学自然语言处理](2026/MICCAI.md#nlp) 14 · [基础模型与多模态表征学习](2026/MICCAI.md#foundation) 63 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/MICCAI.md#trust) 53 · [数据集与基准](2026/MICCAI.md#dataset) 12 · [形状建模、图谱与数字孪生](2026/MICCAI.md#shape) 25 · [诊断、检测与分类](2026/MICCAI.md#diagnosis) 104 · [以人为中心的健康与交互设计](2026/MICCAI.md#hci) 4 · [其他](2026/MICCAI.md#other) 14
- **[UAI 2026](2026/UAI.md)** (6)
  <br>[康复、假肢与辅助技术](2026/UAI.md#rehab) 1 · [公共卫生与流行病学](2026/UAI.md#publichealth) 2 · [药物发现、治疗与治疗规划](2026/UAI.md#drug) 2 · [电子病历、临床预测与决策支持](2026/UAI.md#ehr) 1
- **[ECCV 2026](2026/ECCV.md)** (122)
  <br>[医学报告生成](2026/ECCV.md#report) 8 · [心理健康与精神疾病](2026/ECCV.md#mental) 1 · [手术、内镜与介入机器人](2026/ECCV.md#surgery) 2 · [康复、假肢与辅助技术](2026/ECCV.md#rehab) 1 · [脑解码、脑机接口与神经信号](2026/ECCV.md#neuro) 5 · [生理信号与可穿戴健康](2026/ECCV.md#signal) 6 · [计算病理](2026/ECCV.md#pathology) 17 · [基因组、组学与细胞生物学](2026/ECCV.md#omics) 8 · [电子病历、临床预测与决策支持](2026/ECCV.md#ehr) 3 · [分割](2026/ECCV.md#segmentation) 20 · [配准](2026/ECCV.md#registration) 1 · [重建与图像增强](2026/ECCV.md#reconstruction) 14 · [图像合成、生成与数据增强](2026/ECCV.md#synthesis) 9 · [医学视觉-语言与多模态大模型](2026/ECCV.md#vlm) 10 · [医学大语言模型、智能体与推理](2026/ECCV.md#llm) 6 · [临床与生物医学自然语言处理](2026/ECCV.md#nlp) 2 · [基础模型与多模态表征学习](2026/ECCV.md#foundation) 1 · [数据集与基准](2026/ECCV.md#dataset) 1 · [诊断、检测与分类](2026/ECCV.md#diagnosis) 7
- **[SDM 2026](2026/SDM.md)** (3)
  <br>[基因组、组学与细胞生物学](2026/SDM.md#omics) 1 · [医学大语言模型、智能体与推理](2026/SDM.md#llm) 1 · [诊断、检测与分类](2026/SDM.md#diagnosis) 1
- **[NeurIPS 2026](2026/NeurIPS.md)** (392)
  <br>[医学报告生成](2026/NeurIPS.md#report) 10 · [心理健康与精神疾病](2026/NeurIPS.md#mental) 7 · [手术、内镜与介入机器人](2026/NeurIPS.md#surgery) 7 · [康复、假肢与辅助技术](2026/NeurIPS.md#rehab) 2 · [脑解码、脑机接口与神经信号](2026/NeurIPS.md#neuro) 50 · [生理信号与可穿戴健康](2026/NeurIPS.md#signal) 16 · [计算病理](2026/NeurIPS.md#pathology) 28 · [公共卫生与流行病学](2026/NeurIPS.md#publichealth) 5 · [药物发现、治疗与治疗规划](2026/NeurIPS.md#drug) 31 · [基因组、组学与细胞生物学](2026/NeurIPS.md#omics) 70 · [电子病历、临床预测与决策支持](2026/NeurIPS.md#ehr) 27 · [分割](2026/NeurIPS.md#segmentation) 20 · [配准](2026/NeurIPS.md#registration) 2 · [重建与图像增强](2026/NeurIPS.md#reconstruction) 6 · [图像合成、生成与数据增强](2026/NeurIPS.md#synthesis) 12 · [医学视觉-语言与多模态大模型](2026/NeurIPS.md#vlm) 22 · [医学大语言模型、智能体与推理](2026/NeurIPS.md#llm) 37 · [临床与生物医学自然语言处理](2026/NeurIPS.md#nlp) 2 · [基础模型与多模态表征学习](2026/NeurIPS.md#foundation) 10 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/NeurIPS.md#trust) 8 · [数据集与基准](2026/NeurIPS.md#dataset) 6 · [形状建模、图谱与数字孪生](2026/NeurIPS.md#shape) 4 · [诊断、检测与分类](2026/NeurIPS.md#diagnosis) 8 · [其他](2026/NeurIPS.md#other) 2
- **[EMNLP 2026](2026/EMNLP.md)** (278)
  <br>[医学报告生成](2026/EMNLP.md#report) 15 · [心理健康与精神疾病](2026/EMNLP.md#mental) 43 · [手术、内镜与介入机器人](2026/EMNLP.md#surgery) 4 · [脑解码、脑机接口与神经信号](2026/EMNLP.md#neuro) 2 · [生理信号与可穿戴健康](2026/EMNLP.md#signal) 5 · [计算病理](2026/EMNLP.md#pathology) 1 · [公共卫生与流行病学](2026/EMNLP.md#publichealth) 6 · [药物发现、治疗与治疗规划](2026/EMNLP.md#drug) 15 · [基因组、组学与细胞生物学](2026/EMNLP.md#omics) 5 · [电子病历、临床预测与决策支持](2026/EMNLP.md#ehr) 26 · [图像合成、生成与数据增强](2026/EMNLP.md#synthesis) 3 · [医学视觉-语言与多模态大模型](2026/EMNLP.md#vlm) 26 · [医学大语言模型、智能体与推理](2026/EMNLP.md#llm) 90 · [临床与生物医学自然语言处理](2026/EMNLP.md#nlp) 20 · [基础模型与多模态表征学习](2026/EMNLP.md#foundation) 2 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/EMNLP.md#trust) 4 · [数据集与基准](2026/EMNLP.md#dataset) 3 · [诊断、检测与分类](2026/EMNLP.md#diagnosis) 6 · [以人为中心的健康与交互设计](2026/EMNLP.md#hci) 2
- **[AAAI 2026](2026/AAAI.md)** (296)
  <br>[医学报告生成](2026/AAAI.md#report) 15 · [心理健康与精神疾病](2026/AAAI.md#mental) 26 · [手术、内镜与介入机器人](2026/AAAI.md#surgery) 13 · [康复、假肢与辅助技术](2026/AAAI.md#rehab) 2 · [脑解码、脑机接口与神经信号](2026/AAAI.md#neuro) 24 · [生理信号与可穿戴健康](2026/AAAI.md#signal) 11 · [计算病理](2026/AAAI.md#pathology) 16 · [公共卫生与流行病学](2026/AAAI.md#publichealth) 9 · [药物发现、治疗与治疗规划](2026/AAAI.md#drug) 15 · [基因组、组学与细胞生物学](2026/AAAI.md#omics) 24 · [电子病历、临床预测与决策支持](2026/AAAI.md#ehr) 17 · [分割](2026/AAAI.md#segmentation) 29 · [配准](2026/AAAI.md#registration) 1 · [重建与图像增强](2026/AAAI.md#reconstruction) 12 · [图像合成、生成与数据增强](2026/AAAI.md#synthesis) 8 · [医学视觉-语言与多模态大模型](2026/AAAI.md#vlm) 14 · [医学大语言模型、智能体与推理](2026/AAAI.md#llm) 24 · [临床与生物医学自然语言处理](2026/AAAI.md#nlp) 3 · [基础模型与多模态表征学习](2026/AAAI.md#foundation) 5 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/AAAI.md#trust) 13 · [数据集与基准](2026/AAAI.md#dataset) 1 · [诊断、检测与分类](2026/AAAI.md#diagnosis) 13 · [其他](2026/AAAI.md#other) 1
- **[CHI 2026](2026/CHI.md)** (172)
  <br>[心理健康与精神疾病](2026/CHI.md#mental) 54 · [手术、内镜与介入机器人](2026/CHI.md#surgery) 7 · [康复、假肢与辅助技术](2026/CHI.md#rehab) 11 · [脑解码、脑机接口与神经信号](2026/CHI.md#neuro) 2 · [生理信号与可穿戴健康](2026/CHI.md#signal) 12 · [公共卫生与流行病学](2026/CHI.md#publichealth) 2 · [药物发现、治疗与治疗规划](2026/CHI.md#drug) 1 · [基因组、组学与细胞生物学](2026/CHI.md#omics) 1 · [电子病历、临床预测与决策支持](2026/CHI.md#ehr) 11 · [医学大语言模型、智能体与推理](2026/CHI.md#llm) 15 · [临床与生物医学自然语言处理](2026/CHI.md#nlp) 5 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/CHI.md#trust) 6 · [数据集与基准](2026/CHI.md#dataset) 4 · [诊断、检测与分类](2026/CHI.md#diagnosis) 13 · [以人为中心的健康与交互设计](2026/CHI.md#hci) 27 · [其他](2026/CHI.md#other) 1
- **[ICRA 2026](2026/ICRA.md)** (104)
  <br>[心理健康与精神疾病](2026/ICRA.md#mental) 3 · [手术、内镜与介入机器人](2026/ICRA.md#surgery) 60 · [康复、假肢与辅助技术](2026/ICRA.md#rehab) 25 · [脑解码、脑机接口与神经信号](2026/ICRA.md#neuro) 5 · [生理信号与可穿戴健康](2026/ICRA.md#signal) 2 · [临床与生物医学自然语言处理](2026/ICRA.md#nlp) 2 · [形状建模、图谱与数字孪生](2026/ICRA.md#shape) 2 · [诊断、检测与分类](2026/ICRA.md#diagnosis) 5
- **[ICASSP 2026](2026/ICASSP.md)** (520)
  <br>[医学报告生成](2026/ICASSP.md#report) 11 · [心理健康与精神疾病](2026/ICASSP.md#mental) 30 · [手术、内镜与介入机器人](2026/ICASSP.md#surgery) 17 · [康复、假肢与辅助技术](2026/ICASSP.md#rehab) 12 · [脑解码、脑机接口与神经信号](2026/ICASSP.md#neuro) 89 · [生理信号与可穿戴健康](2026/ICASSP.md#signal) 76 · [计算病理](2026/ICASSP.md#pathology) 27 · [公共卫生与流行病学](2026/ICASSP.md#publichealth) 3 · [药物发现、治疗与治疗规划](2026/ICASSP.md#drug) 10 · [基因组、组学与细胞生物学](2026/ICASSP.md#omics) 8 · [电子病历、临床预测与决策支持](2026/ICASSP.md#ehr) 7 · [分割](2026/ICASSP.md#segmentation) 83 · [配准](2026/ICASSP.md#registration) 4 · [重建与图像增强](2026/ICASSP.md#reconstruction) 31 · [图像合成、生成与数据增强](2026/ICASSP.md#synthesis) 16 · [医学视觉-语言与多模态大模型](2026/ICASSP.md#vlm) 11 · [医学大语言模型、智能体与推理](2026/ICASSP.md#llm) 20 · [临床与生物医学自然语言处理](2026/ICASSP.md#nlp) 9 · [基础模型与多模态表征学习](2026/ICASSP.md#foundation) 7 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/ICASSP.md#trust) 11 · [数据集与基准](2026/ICASSP.md#dataset) 1 · [诊断、检测与分类](2026/ICASSP.md#diagnosis) 35 · [以人为中心的健康与交互设计](2026/ICASSP.md#hci) 2
- **[CVPR 2026](2026/CVPR.md)** (182)
  <br>[医学报告生成](2026/CVPR.md#report) 8 · [心理健康与精神疾病](2026/CVPR.md#mental) 1 · [手术、内镜与介入机器人](2026/CVPR.md#surgery) 11 · [脑解码、脑机接口与神经信号](2026/CVPR.md#neuro) 13 · [生理信号与可穿戴健康](2026/CVPR.md#signal) 3 · [计算病理](2026/CVPR.md#pathology) 24 · [药物发现、治疗与治疗规划](2026/CVPR.md#drug) 3 · [基因组、组学与细胞生物学](2026/CVPR.md#omics) 12 · [电子病历、临床预测与决策支持](2026/CVPR.md#ehr) 3 · [分割](2026/CVPR.md#segmentation) 33 · [配准](2026/CVPR.md#registration) 2 · [重建与图像增强](2026/CVPR.md#reconstruction) 12 · [图像合成、生成与数据增强](2026/CVPR.md#synthesis) 11 · [医学视觉-语言与多模态大模型](2026/CVPR.md#vlm) 21 · [医学大语言模型、智能体与推理](2026/CVPR.md#llm) 6 · [临床与生物医学自然语言处理](2026/CVPR.md#nlp) 2 · [基础模型与多模态表征学习](2026/CVPR.md#foundation) 5 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2026/CVPR.md#trust) 3 · [数据集与基准](2026/CVPR.md#dataset) 2 · [诊断、检测与分类](2026/CVPR.md#diagnosis) 7
- **[DASFAA 2026](2026/DASFAA.md)** (21)
  <br>[心理健康与精神疾病](2026/DASFAA.md#mental) 2 · [脑解码、脑机接口与神经信号](2026/DASFAA.md#neuro) 3 · [生理信号与可穿戴健康](2026/DASFAA.md#signal) 1 · [药物发现、治疗与治疗规划](2026/DASFAA.md#drug) 8 · [基因组、组学与细胞生物学](2026/DASFAA.md#omics) 3 · [医学视觉-语言与多模态大模型](2026/DASFAA.md#vlm) 2 · [医学大语言模型、智能体与推理](2026/DASFAA.md#llm) 1 · [基础模型与多模态表征学习](2026/DASFAA.md#foundation) 1
- **BIBM 2026**：待上线

### [2025](2025/README.md) · 3696 篇

- **[ACL 2025](2025/ACL.md)** (120)
  <br>[医学报告生成](2025/ACL.md#report) 8 · [心理健康与精神疾病](2025/ACL.md#mental) 25 · [脑解码、脑机接口与神经信号](2025/ACL.md#neuro) 1 · [生理信号与可穿戴健康](2025/ACL.md#signal) 4 · [计算病理](2025/ACL.md#pathology) 1 · [药物发现、治疗与治疗规划](2025/ACL.md#drug) 5 · [基因组、组学与细胞生物学](2025/ACL.md#omics) 4 · [电子病历、临床预测与决策支持](2025/ACL.md#ehr) 5 · [图像合成、生成与数据增强](2025/ACL.md#synthesis) 4 · [医学视觉-语言与多模态大模型](2025/ACL.md#vlm) 8 · [医学大语言模型、智能体与推理](2025/ACL.md#llm) 37 · [临床与生物医学自然语言处理](2025/ACL.md#nlp) 15 · [基础模型与多模态表征学习](2025/ACL.md#foundation) 1 · [诊断、检测与分类](2025/ACL.md#diagnosis) 2
- **[IJCAI 2025](2025/IJCAI.md)** (79)
  <br>[医学报告生成](2025/IJCAI.md#report) 2 · [心理健康与精神疾病](2025/IJCAI.md#mental) 4 · [脑解码、脑机接口与神经信号](2025/IJCAI.md#neuro) 4 · [生理信号与可穿戴健康](2025/IJCAI.md#signal) 6 · [计算病理](2025/IJCAI.md#pathology) 6 · [药物发现、治疗与治疗规划](2025/IJCAI.md#drug) 8 · [基因组、组学与细胞生物学](2025/IJCAI.md#omics) 8 · [电子病历、临床预测与决策支持](2025/IJCAI.md#ehr) 8 · [分割](2025/IJCAI.md#segmentation) 8 · [重建与图像增强](2025/IJCAI.md#reconstruction) 1 · [图像合成、生成与数据增强](2025/IJCAI.md#synthesis) 3 · [医学视觉-语言与多模态大模型](2025/IJCAI.md#vlm) 3 · [医学大语言模型、智能体与推理](2025/IJCAI.md#llm) 6 · [基础模型与多模态表征学习](2025/IJCAI.md#foundation) 3 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/IJCAI.md#trust) 1 · [数据集与基准](2025/IJCAI.md#dataset) 1 · [诊断、检测与分类](2025/IJCAI.md#diagnosis) 4 · [以人为中心的健康与交互设计](2025/IJCAI.md#hci) 2 · [其他](2025/IJCAI.md#other) 1
- **[ISMB 2025](2025/ISMB.md)** (37)
  <br>[计算病理](2025/ISMB.md#pathology) 2 · [公共卫生与流行病学](2025/ISMB.md#publichealth) 1 · [药物发现、治疗与治疗规划](2025/ISMB.md#drug) 6 · [基因组、组学与细胞生物学](2025/ISMB.md#omics) 25 · [医学大语言模型、智能体与推理](2025/ISMB.md#llm) 1 · [临床与生物医学自然语言处理](2025/ISMB.md#nlp) 1 · [基础模型与多模态表征学习](2025/ISMB.md#foundation) 1
- **[ICML 2025](2025/ICML.md)** (76)
  <br>[心理健康与精神疾病](2025/ICML.md#mental) 2 · [脑解码、脑机接口与神经信号](2025/ICML.md#neuro) 6 · [生理信号与可穿戴健康](2025/ICML.md#signal) 5 · [计算病理](2025/ICML.md#pathology) 3 · [公共卫生与流行病学](2025/ICML.md#publichealth) 2 · [药物发现、治疗与治疗规划](2025/ICML.md#drug) 11 · [基因组、组学与细胞生物学](2025/ICML.md#omics) 18 · [电子病历、临床预测与决策支持](2025/ICML.md#ehr) 3 · [分割](2025/ICML.md#segmentation) 3 · [重建与图像增强](2025/ICML.md#reconstruction) 1 · [图像合成、生成与数据增强](2025/ICML.md#synthesis) 2 · [医学视觉-语言与多模态大模型](2025/ICML.md#vlm) 2 · [医学大语言模型、智能体与推理](2025/ICML.md#llm) 7 · [临床与生物医学自然语言处理](2025/ICML.md#nlp) 2 · [基础模型与多模态表征学习](2025/ICML.md#foundation) 6 · [诊断、检测与分类](2025/ICML.md#diagnosis) 3
- **[KDD 2025](2025/KDD.md)** (43)
  <br>[心理健康与精神疾病](2025/KDD.md#mental) 1 · [手术、内镜与介入机器人](2025/KDD.md#surgery) 2 · [公共卫生与流行病学](2025/KDD.md#publichealth) 4 · [药物发现、治疗与治疗规划](2025/KDD.md#drug) 10 · [基因组、组学与细胞生物学](2025/KDD.md#omics) 8 · [电子病历、临床预测与决策支持](2025/KDD.md#ehr) 8 · [分割](2025/KDD.md#segmentation) 2 · [图像合成、生成与数据增强](2025/KDD.md#synthesis) 2 · [医学大语言模型、智能体与推理](2025/KDD.md#llm) 2 · [临床与生物医学自然语言处理](2025/KDD.md#nlp) 1 · [诊断、检测与分类](2025/KDD.md#diagnosis) 2 · [以人为中心的健康与交互设计](2025/KDD.md#hci) 1
- **[MICCAI 2025](2025/MICCAI.md)** (1027)
  <br>[医学报告生成](2025/MICCAI.md#report) 24 · [心理健康与精神疾病](2025/MICCAI.md#mental) 6 · [手术、内镜与介入机器人](2025/MICCAI.md#surgery) 84 · [康复、假肢与辅助技术](2025/MICCAI.md#rehab) 1 · [脑解码、脑机接口与神经信号](2025/MICCAI.md#neuro) 45 · [生理信号与可穿戴健康](2025/MICCAI.md#signal) 9 · [计算病理](2025/MICCAI.md#pathology) 76 · [公共卫生与流行病学](2025/MICCAI.md#publichealth) 1 · [药物发现、治疗与治疗规划](2025/MICCAI.md#drug) 7 · [基因组、组学与细胞生物学](2025/MICCAI.md#omics) 25 · [电子病历、临床预测与决策支持](2025/MICCAI.md#ehr) 30 · [分割](2025/MICCAI.md#segmentation) 196 · [配准](2025/MICCAI.md#registration) 22 · [重建与图像增强](2025/MICCAI.md#reconstruction) 86 · [图像合成、生成与数据增强](2025/MICCAI.md#synthesis) 78 · [医学视觉-语言与多模态大模型](2025/MICCAI.md#vlm) 45 · [医学大语言模型、智能体与推理](2025/MICCAI.md#llm) 27 · [临床与生物医学自然语言处理](2025/MICCAI.md#nlp) 13 · [基础模型与多模态表征学习](2025/MICCAI.md#foundation) 37 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/MICCAI.md#trust) 52 · [数据集与基准](2025/MICCAI.md#dataset) 14 · [形状建模、图谱与数字孪生](2025/MICCAI.md#shape) 23 · [诊断、检测与分类](2025/MICCAI.md#diagnosis) 114 · [以人为中心的健康与交互设计](2025/MICCAI.md#hci) 3 · [其他](2025/MICCAI.md#other) 9
- **[UAI 2025](2025/UAI.md)** (2)
  <br>[图像合成、生成与数据增强](2025/UAI.md#synthesis) 1 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/UAI.md#trust) 1
- **[ICCV 2025](2025/ICCV.md)** (93)
  <br>[医学报告生成](2025/ICCV.md#report) 2 · [心理健康与精神疾病](2025/ICCV.md#mental) 1 · [手术、内镜与介入机器人](2025/ICCV.md#surgery) 4 · [康复、假肢与辅助技术](2025/ICCV.md#rehab) 1 · [脑解码、脑机接口与神经信号](2025/ICCV.md#neuro) 3 · [生理信号与可穿戴健康](2025/ICCV.md#signal) 4 · [计算病理](2025/ICCV.md#pathology) 19 · [基因组、组学与细胞生物学](2025/ICCV.md#omics) 4 · [分割](2025/ICCV.md#segmentation) 23 · [重建与图像增强](2025/ICCV.md#reconstruction) 4 · [图像合成、生成与数据增强](2025/ICCV.md#synthesis) 4 · [医学视觉-语言与多模态大模型](2025/ICCV.md#vlm) 8 · [医学大语言模型、智能体与推理](2025/ICCV.md#llm) 2 · [临床与生物医学自然语言处理](2025/ICCV.md#nlp) 1 · [基础模型与多模态表征学习](2025/ICCV.md#foundation) 10 · [数据集与基准](2025/ICCV.md#dataset) 1 · [诊断、检测与分类](2025/ICCV.md#diagnosis) 2
- **[SDM 2025](2025/SDM.md)** (5)
  <br>[药物发现、治疗与治疗规划](2025/SDM.md#drug) 2 · [电子病历、临床预测与决策支持](2025/SDM.md#ehr) 2 · [分割](2025/SDM.md#segmentation) 1
- **[NeurIPS 2025](2025/NeurIPS.md)** (201)
  <br>[医学报告生成](2025/NeurIPS.md#report) 2 · [心理健康与精神疾病](2025/NeurIPS.md#mental) 2 · [手术、内镜与介入机器人](2025/NeurIPS.md#surgery) 5 · [脑解码、脑机接口与神经信号](2025/NeurIPS.md#neuro) 31 · [生理信号与可穿戴健康](2025/NeurIPS.md#signal) 9 · [计算病理](2025/NeurIPS.md#pathology) 18 · [公共卫生与流行病学](2025/NeurIPS.md#publichealth) 2 · [药物发现、治疗与治疗规划](2025/NeurIPS.md#drug) 18 · [基因组、组学与细胞生物学](2025/NeurIPS.md#omics) 29 · [电子病历、临床预测与决策支持](2025/NeurIPS.md#ehr) 12 · [分割](2025/NeurIPS.md#segmentation) 10 · [重建与图像增强](2025/NeurIPS.md#reconstruction) 7 · [图像合成、生成与数据增强](2025/NeurIPS.md#synthesis) 5 · [医学视觉-语言与多模态大模型](2025/NeurIPS.md#vlm) 10 · [医学大语言模型、智能体与推理](2025/NeurIPS.md#llm) 14 · [临床与生物医学自然语言处理](2025/NeurIPS.md#nlp) 2 · [基础模型与多模态表征学习](2025/NeurIPS.md#foundation) 4 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/NeurIPS.md#trust) 7 · [数据集与基准](2025/NeurIPS.md#dataset) 2 · [形状建模、图谱与数字孪生](2025/NeurIPS.md#shape) 1 · [诊断、检测与分类](2025/NeurIPS.md#diagnosis) 10 · [以人为中心的健康与交互设计](2025/NeurIPS.md#hci) 1
- **[EMNLP 2025](2025/EMNLP.md)** (128)
  <br>[医学报告生成](2025/EMNLP.md#report) 9 · [心理健康与精神疾病](2025/EMNLP.md#mental) 30 · [手术、内镜与介入机器人](2025/EMNLP.md#surgery) 1 · [脑解码、脑机接口与神经信号](2025/EMNLP.md#neuro) 2 · [生理信号与可穿戴健康](2025/EMNLP.md#signal) 4 · [计算病理](2025/EMNLP.md#pathology) 1 · [公共卫生与流行病学](2025/EMNLP.md#publichealth) 1 · [药物发现、治疗与治疗规划](2025/EMNLP.md#drug) 9 · [基因组、组学与细胞生物学](2025/EMNLP.md#omics) 2 · [电子病历、临床预测与决策支持](2025/EMNLP.md#ehr) 5 · [图像合成、生成与数据增强](2025/EMNLP.md#synthesis) 6 · [医学视觉-语言与多模态大模型](2025/EMNLP.md#vlm) 3 · [医学大语言模型、智能体与推理](2025/EMNLP.md#llm) 41 · [临床与生物医学自然语言处理](2025/EMNLP.md#nlp) 11 · [基础模型与多模态表征学习](2025/EMNLP.md#foundation) 1 · [数据集与基准](2025/EMNLP.md#dataset) 1 · [诊断、检测与分类](2025/EMNLP.md#diagnosis) 1
- **[BIBM 2025](2025/BIBM.md)** (1016)
  <br>[医学报告生成](2025/BIBM.md#report) 15 · [心理健康与精神疾病](2025/BIBM.md#mental) 29 · [手术、内镜与介入机器人](2025/BIBM.md#surgery) 23 · [脑解码、脑机接口与神经信号](2025/BIBM.md#neuro) 62 · [生理信号与可穿戴健康](2025/BIBM.md#signal) 47 · [计算病理](2025/BIBM.md#pathology) 38 · [公共卫生与流行病学](2025/BIBM.md#publichealth) 10 · [药物发现、治疗与治疗规划](2025/BIBM.md#drug) 123 · [基因组、组学与细胞生物学](2025/BIBM.md#omics) 157 · [电子病历、临床预测与决策支持](2025/BIBM.md#ehr) 50 · [分割](2025/BIBM.md#segmentation) 152 · [配准](2025/BIBM.md#registration) 9 · [重建与图像增强](2025/BIBM.md#reconstruction) 30 · [图像合成、生成与数据增强](2025/BIBM.md#synthesis) 24 · [医学视觉-语言与多模态大模型](2025/BIBM.md#vlm) 23 · [医学大语言模型、智能体与推理](2025/BIBM.md#llm) 47 · [临床与生物医学自然语言处理](2025/BIBM.md#nlp) 25 · [基础模型与多模态表征学习](2025/BIBM.md#foundation) 19 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/BIBM.md#trust) 34 · [形状建模、图谱与数字孪生](2025/BIBM.md#shape) 3 · [诊断、检测与分类](2025/BIBM.md#diagnosis) 76 · [以人为中心的健康与交互设计](2025/BIBM.md#hci) 14 · [其他](2025/BIBM.md#other) 6
- **[AAAI 2025](2025/AAAI.md)** (158)
  <br>[医学报告生成](2025/AAAI.md#report) 5 · [心理健康与精神疾病](2025/AAAI.md#mental) 6 · [手术、内镜与介入机器人](2025/AAAI.md#surgery) 3 · [脑解码、脑机接口与神经信号](2025/AAAI.md#neuro) 9 · [生理信号与可穿戴健康](2025/AAAI.md#signal) 5 · [计算病理](2025/AAAI.md#pathology) 12 · [公共卫生与流行病学](2025/AAAI.md#publichealth) 3 · [药物发现、治疗与治疗规划](2025/AAAI.md#drug) 15 · [基因组、组学与细胞生物学](2025/AAAI.md#omics) 17 · [电子病历、临床预测与决策支持](2025/AAAI.md#ehr) 3 · [分割](2025/AAAI.md#segmentation) 22 · [重建与图像增强](2025/AAAI.md#reconstruction) 7 · [图像合成、生成与数据增强](2025/AAAI.md#synthesis) 3 · [医学视觉-语言与多模态大模型](2025/AAAI.md#vlm) 7 · [医学大语言模型、智能体与推理](2025/AAAI.md#llm) 9 · [临床与生物医学自然语言处理](2025/AAAI.md#nlp) 2 · [基础模型与多模态表征学习](2025/AAAI.md#foundation) 4 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/AAAI.md#trust) 11 · [数据集与基准](2025/AAAI.md#dataset) 2 · [诊断、检测与分类](2025/AAAI.md#diagnosis) 11 · [其他](2025/AAAI.md#other) 2
- **[CHI 2025](2025/CHI.md)** (120)
  <br>[心理健康与精神疾病](2025/CHI.md#mental) 29 · [手术、内镜与介入机器人](2025/CHI.md#surgery) 3 · [康复、假肢与辅助技术](2025/CHI.md#rehab) 3 · [脑解码、脑机接口与神经信号](2025/CHI.md#neuro) 3 · [生理信号与可穿戴健康](2025/CHI.md#signal) 12 · [计算病理](2025/CHI.md#pathology) 1 · [公共卫生与流行病学](2025/CHI.md#publichealth) 6 · [药物发现、治疗与治疗规划](2025/CHI.md#drug) 5 · [电子病历、临床预测与决策支持](2025/CHI.md#ehr) 7 · [图像合成、生成与数据增强](2025/CHI.md#synthesis) 1 · [医学大语言模型、智能体与推理](2025/CHI.md#llm) 8 · [临床与生物医学自然语言处理](2025/CHI.md#nlp) 6 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/CHI.md#trust) 4 · [诊断、检测与分类](2025/CHI.md#diagnosis) 14 · [以人为中心的健康与交互设计](2025/CHI.md#hci) 16 · [其他](2025/CHI.md#other) 2
- **[ICRA 2025](2025/ICRA.md)** (79)
  <br>[心理健康与精神疾病](2025/ICRA.md#mental) 1 · [手术、内镜与介入机器人](2025/ICRA.md#surgery) 42 · [康复、假肢与辅助技术](2025/ICRA.md#rehab) 23 · [脑解码、脑机接口与神经信号](2025/ICRA.md#neuro) 2 · [生理信号与可穿戴健康](2025/ICRA.md#signal) 3 · [基因组、组学与细胞生物学](2025/ICRA.md#omics) 1 · [分割](2025/ICRA.md#segmentation) 1 · [配准](2025/ICRA.md#registration) 1 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/ICRA.md#trust) 1 · [形状建模、图谱与数字孪生](2025/ICRA.md#shape) 1 · [诊断、检测与分类](2025/ICRA.md#diagnosis) 2 · [其他](2025/ICRA.md#other) 1
- **[ICASSP 2025](2025/ICASSP.md)** (361)
  <br>[医学报告生成](2025/ICASSP.md#report) 3 · [心理健康与精神疾病](2025/ICASSP.md#mental) 18 · [手术、内镜与介入机器人](2025/ICASSP.md#surgery) 11 · [康复、假肢与辅助技术](2025/ICASSP.md#rehab) 11 · [脑解码、脑机接口与神经信号](2025/ICASSP.md#neuro) 61 · [生理信号与可穿戴健康](2025/ICASSP.md#signal) 57 · [计算病理](2025/ICASSP.md#pathology) 18 · [公共卫生与流行病学](2025/ICASSP.md#publichealth) 3 · [药物发现、治疗与治疗规划](2025/ICASSP.md#drug) 4 · [基因组、组学与细胞生物学](2025/ICASSP.md#omics) 7 · [电子病历、临床预测与决策支持](2025/ICASSP.md#ehr) 4 · [分割](2025/ICASSP.md#segmentation) 71 · [配准](2025/ICASSP.md#registration) 2 · [重建与图像增强](2025/ICASSP.md#reconstruction) 16 · [图像合成、生成与数据增强](2025/ICASSP.md#synthesis) 7 · [医学视觉-语言与多模态大模型](2025/ICASSP.md#vlm) 2 · [医学大语言模型、智能体与推理](2025/ICASSP.md#llm) 6 · [临床与生物医学自然语言处理](2025/ICASSP.md#nlp) 12 · [基础模型与多模态表征学习](2025/ICASSP.md#foundation) 9 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/ICASSP.md#trust) 13 · [数据集与基准](2025/ICASSP.md#dataset) 3 · [形状建模、图谱与数字孪生](2025/ICASSP.md#shape) 2 · [诊断、检测与分类](2025/ICASSP.md#diagnosis) 19 · [以人为中心的健康与交互设计](2025/ICASSP.md#hci) 2
- **[NAACL 2025](2025/NAACL.md)** (42)
  <br>[医学报告生成](2025/NAACL.md#report) 4 · [心理健康与精神疾病](2025/NAACL.md#mental) 9 · [脑解码、脑机接口与神经信号](2025/NAACL.md#neuro) 1 · [生理信号与可穿戴健康](2025/NAACL.md#signal) 1 · [药物发现、治疗与治疗规划](2025/NAACL.md#drug) 1 · [电子病历、临床预测与决策支持](2025/NAACL.md#ehr) 2 · [图像合成、生成与数据增强](2025/NAACL.md#synthesis) 1 · [医学视觉-语言与多模态大模型](2025/NAACL.md#vlm) 5 · [医学大语言模型、智能体与推理](2025/NAACL.md#llm) 11 · [临床与生物医学自然语言处理](2025/NAACL.md#nlp) 5 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/NAACL.md#trust) 1 · [数据集与基准](2025/NAACL.md#dataset) 1
- **[CVPR 2025](2025/CVPR.md)** (99)
  <br>[医学报告生成](2025/CVPR.md#report) 4 · [心理健康与精神疾病](2025/CVPR.md#mental) 1 · [手术、内镜与介入机器人](2025/CVPR.md#surgery) 2 · [脑解码、脑机接口与神经信号](2025/CVPR.md#neuro) 1 · [生理信号与可穿戴健康](2025/CVPR.md#signal) 2 · [计算病理](2025/CVPR.md#pathology) 17 · [药物发现、治疗与治疗规划](2025/CVPR.md#drug) 1 · [基因组、组学与细胞生物学](2025/CVPR.md#omics) 5 · [电子病历、临床预测与决策支持](2025/CVPR.md#ehr) 3 · [分割](2025/CVPR.md#segmentation) 31 · [配准](2025/CVPR.md#registration) 1 · [重建与图像增强](2025/CVPR.md#reconstruction) 4 · [图像合成、生成与数据增强](2025/CVPR.md#synthesis) 9 · [医学视觉-语言与多模态大模型](2025/CVPR.md#vlm) 6 · [医学大语言模型、智能体与推理](2025/CVPR.md#llm) 1 · [临床与生物医学自然语言处理](2025/CVPR.md#nlp) 1 · [基础模型与多模态表征学习](2025/CVPR.md#foundation) 1 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/CVPR.md#trust) 3 · [数据集与基准](2025/CVPR.md#dataset) 1 · [诊断、检测与分类](2025/CVPR.md#diagnosis) 5
- **[DASFAA 2025](2025/DASFAA.md)** (10)
  <br>[药物发现、治疗与治疗规划](2025/DASFAA.md#drug) 5 · [电子病历、临床预测与决策支持](2025/DASFAA.md#ehr) 1 · [医学大语言模型、智能体与推理](2025/DASFAA.md#llm) 1 · [临床与生物医学自然语言处理](2025/DASFAA.md#nlp) 2 · [可信与鲁棒AI：公平、隐私、泛化与可解释](2025/DASFAA.md#trust) 1


## 统计

按会议（点击数字进入对应页面）：

| 会议 | 2026 | 2025 |
| --- | ---: | ---: |
| ACL | [185](2026/ACL.md) | [120](2025/ACL.md) |
| IJCAI | [105](2026/IJCAI.md) | [79](2025/IJCAI.md) |
| ISMB | [38](2026/ISMB.md) | [37](2025/ISMB.md) |
| ICML | [204](2026/ICML.md) | [76](2025/ICML.md) |
| KDD | [110](2026/KDD.md) | [43](2025/KDD.md) |
| MICCAI | [1165](2026/MICCAI.md) | [1027](2025/MICCAI.md) |
| UAI | [6](2026/UAI.md) | [2](2025/UAI.md) |
| ICCV | — | [93](2025/ICCV.md) |
| ECCV | [122](2026/ECCV.md) | — |
| SDM | [3](2026/SDM.md) | [5](2025/SDM.md) |
| NeurIPS | [392](2026/NeurIPS.md) | [201](2025/NeurIPS.md) |
| EMNLP | [278](2026/EMNLP.md) | [128](2025/EMNLP.md) |
| BIBM | 待上线 | [1016](2025/BIBM.md) |
| AAAI | [296](2026/AAAI.md) | [158](2025/AAAI.md) |
| CHI | [172](2026/CHI.md) | [120](2025/CHI.md) |
| ICRA | [104](2026/ICRA.md) | [79](2025/ICRA.md) |
| ICASSP | [520](2026/ICASSP.md) | [361](2025/ICASSP.md) |
| NAACL | — | [42](2025/NAACL.md) |
| CVPR | [182](2026/CVPR.md) | [99](2025/CVPR.md) |
| DASFAA | [21](2026/DASFAA.md) | [10](2025/DASFAA.md) |
| **合计** | **3903** | **3696** |

按分类（两年合计）：

| 分类 | 篇数 |
| --- | ---: |
| Medical Report Generation｜医学报告生成 | 203 |
| Mental Health & Psychiatry｜心理健康与精神疾病 | 396 |
| Surgery, Endoscopy & Interventional Robotics｜手术、内镜与介入机器人 | 410 |
| Rehabilitation, Prosthetics & Assistive Technology｜康复、假肢与辅助技术 | 96 |
| Brain Decoding, BCI & Neural Signals｜脑解码、脑机接口与神经信号 | 521 |
| Physiological Signals & Wearable Health｜生理信号与可穿戴健康 | 349 |
| Computational Pathology｜计算病理 | 431 |
| Public Health & Epidemiology｜公共卫生与流行病学 | 80 |
| Drug Discovery, Therapeutics & Treatment Planning｜药物发现、治疗与治疗规划 | 370 |
| Genomics, Omics & Cell Biology｜基因组、组学与细胞生物学 | 581 |
| EHR, Clinical Prediction & Decision Support｜电子病历、临床预测与决策支持 | 338 |
| Segmentation｜分割 | 930 |
| Registration｜配准 | 61 |
| Reconstruction & Image Enhancement｜重建与图像增强 | 327 |
| Image Synthesis, Generation & Augmentation｜图像合成、生成与数据增强 | 301 |
| Medical Vision-Language & Multimodal LLMs｜医学视觉-语言与多模态大模型 | 303 |
| Medical LLMs, Agents & Reasoning｜医学大语言模型、智能体与推理 | 568 |
| Clinical & Biomedical NLP｜临床与生物医学自然语言处理 | 171 |
| Foundation Models & Multimodal Representation Learning｜基础模型与多模态表征学习 | 200 |
| Trustworthy & Robust AI: Fairness, Privacy, Generalization & Explainability｜可信与鲁棒AI：公平、隐私、泛化与可解释 | 244 |
| Datasets & Benchmarks｜数据集与基准 | 64 |
| Shape Modeling, Atlases & Digital Twins｜形状建模、图谱与数字孪生 | 63 |
| Diagnosis, Detection & Classification｜诊断、检测与分类 | 475 |
| Human-Centered Health & Interaction Design｜以人为中心的健康与交互设计 | 78 |
| Others｜其他 | 39 |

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
