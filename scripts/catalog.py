"""Venue metadata, browsing groups and short labels used by the indexes."""

YEARS = [2026, 2025]

# Keep CSV order stable. The reader-facing indexes sort conferences alphabetically.
CONFS = dict([
    ('ACL', dict(name='Annual Meeting of the Association for Computational Linguistics', level='A',
                 track='Clinical and Biomedical Applications', scope='Main (Long/Short) + Findings')),
    ('IJCAI', dict(name='International Joint Conference on Artificial Intelligence', level='A',
                   track='Special Track on AI and Health', scope='All tracks; the AI and Health track (2026) is kept whole')),
    ('ISMB', dict(name='Intelligent Systems for Molecular Biology (proceedings in *Bioinformatics*)', level='B',
                  track='Biomedical Informatics', scope='Proceedings papers (Bioinformatics Supplement 1)')),
    ('ICML', dict(name='International Conference on Machine Learning', level='A',
                  track='Application-Driven Machine Learning', scope='PMLR proceedings')),
    ('KDD', dict(name='ACM SIGKDD Conference on Knowledge Discovery and Data Mining', level='A',
                 track='AI for Sciences Track: Biomedical Sciences', scope='Research + ADS papers of both cycles (V.1 + V.2); items of 4 pages or fewer are skipped')),
    ('MICCAI', dict(name='Medical Image Computing and Computer Assisted Intervention', level='B',
                    track='整会医学（无需选 Track）', scope='All main-conference papers')),
    ('UAI', dict(name='Conference on Uncertainty in Artificial Intelligence', level='B',
                 track='Applications: Healthcare', scope='PMLR proceedings')),
    ('ICCV', dict(name='IEEE/CVF International Conference on Computer Vision', level='A',
                  track='Medical and biological vision, cell microscopy', scope='CVF open access (odd years only)')),
    ('ECCV', dict(name='European Conference on Computer Vision', level='B',
                  track='Medical and biological vision, cell microscopy', scope='Springer LNCS (even years only)')),
    ('SDM', dict(name='SIAM International Conference on Data Mining', level='B',
                 track='Healthcare & bioinformatics', scope='SIAM proceedings')),
    ('NeurIPS', dict(name='Conference on Neural Information Processing Systems', level='A',
                     track='AI/ML for health and biotechnology', scope='Main + Datasets & Benchmarks + Position tracks')),
    ('EMNLP', dict(name='Conference on Empirical Methods in Natural Language Processing', level='B',
                   track='Clinical and Biomedical Applications', scope='Main + Findings')),
    ('BIBM', dict(name='IEEE International Conference on Bioinformatics and Biomedicine', level='B',
                  track='Biomedical and Health Informatics', scope='IEEE proceedings')),
    ('AAAI', dict(name='AAAI Conference on Artificial Intelligence', level='A',
                  track='APP: Healthcare & Bioinformatics Applications; CV: Medical and Biological Imaging',
                  scope='Technical + special tracks; student abstracts, demos and other items of 4 pages or fewer are skipped')),
    ('CHI', dict(name='ACM CHI Conference on Human Factors in Computing Systems', level='A',
                 track='Health', scope='Full papers (CHI proceedings)')),
    ('ICRA', dict(name='IEEE International Conference on Robotics and Automation', level='B',
                  track='Medical Robots and Systems; Surgical Robotics', scope='IEEE proceedings')),
    ('ICASSP', dict(name='IEEE International Conference on Acoustics, Speech and Signal Processing', level='B',
                    track='Biomedical Imaging & Signal Processing', scope='IEEE proceedings (main conference)')),
    ('NAACL', dict(name='Annual Conference of the Nations of the Americas Chapter of the ACL', level='B',
                   track='Clinical and Biomedical Applications', scope='Main (Long/Short) + Findings')),
    ('CVPR', dict(name='IEEE/CVF Conference on Computer Vision and Pattern Recognition', level='A',
                  track='Medical and biological vision, cell microscopy', scope='CVF open access')),
    ('DASFAA', dict(name='International Conference on Database Systems for Advanced Applications', level='B',
                    track='Bioinformatics and healthcare', scope='Springer LNCS')),
])

SOURCES = {
    ('ACL', 2025): ('ACL Anthology', 'https://aclanthology.org/events/acl-2025/'),
    ('ACL', 2026): ('ACL Anthology', 'https://aclanthology.org/events/acl-2026/'),
    ('EMNLP', 2025): ('ACL Anthology', 'https://aclanthology.org/events/emnlp-2025/'),
    ('EMNLP', 2026): ('ACL Anthology', 'https://aclanthology.org/events/emnlp-2026/'),
    ('NAACL', 2025): ('ACL Anthology', 'https://aclanthology.org/events/naacl-2025/'),
    ('IJCAI', 2025): ('IJCAI Proceedings', 'https://www.ijcai.org/proceedings/2025/'),
    ('IJCAI', 2026): ('IJCAI Proceedings', 'https://www.ijcai.org/proceedings/2026/'),
    ('ICML', 2025): ('PMLR v267', 'https://proceedings.mlr.press/v267/'),
    ('ICML', 2026): ('PMLR v306', 'https://proceedings.mlr.press/v306/'),
    ('UAI', 2025): ('PMLR v286', 'https://proceedings.mlr.press/v286/'),
    ('UAI', 2026): ('PMLR v337', 'https://proceedings.mlr.press/v337/'),
    ('MICCAI', 2025): ('MICCAI Open Access', 'https://papers.miccai.org/miccai-2025/'),
    ('MICCAI', 2026): ('MICCAI Open Access', 'https://papers.miccai.org/miccai-2026/'),
    ('CVPR', 2025): ('CVF Open Access', 'https://openaccess.thecvf.com/CVPR2025'),
    ('CVPR', 2026): ('CVF Open Access', 'https://openaccess.thecvf.com/CVPR2026'),
    ('ICCV', 2025): ('CVF Open Access', 'https://openaccess.thecvf.com/ICCV2025'),
    ('NeurIPS', 2025): ('NeurIPS Proceedings', 'https://papers.nips.cc/paper_files/paper/2025'),
    ('NeurIPS', 2026): ('NeurIPS 2026 accepted papers', 'https://neurips.cc/virtual/2026/papers.html'),
}
CROSSREF_NOTE = ('Crossref metadata (DOI links)', 'https://api.crossref.org/')

# Conference-years that exist but whose papers are not listed (yet).
NOT_AVAILABLE = {
    ('BIBM', 2026): 'BIBM 2026 暂未收录，等待补充论文集。',
}
# Conference-years that do not exist.
NO_EDITION = {
    ('ICCV', 2026): 'ICCV 为双年会（奇数年），2026 年无 ICCV。',
    ('ECCV', 2025): 'ECCV 为双年会（偶数年），2025 年无 ECCV。',
    ('NAACL', 2026): '2026 年没有 NAACL（下一届为 NAACL 2027）。',
}

# Short Chinese names keep the navigation compact. Full names live in categorize.py.
TOPICS = {
    '语言与基础模型': {
        'llm': '医学大模型与智能体', 'vlm': '医学视觉语言模型', 'report': '医学报告生成',
        'nlp': '临床与生物医学 NLP', 'foundation': '基础模型与表征学习',
    },
    '影像与诊断': {
        'segmentation': '分割', 'diagnosis': '诊断与检测', 'pathology': '计算病理',
        'reconstruction': '重建与增强', 'synthesis': '图像生成', 'registration': '配准',
        'shape': '形状建模与数字孪生',
    },
    '临床与健康': {
        'ehr': '电子病历与决策支持', 'mental': '心理健康', 'publichealth': '公共卫生',
        'hci': '健康交互设计',
    },
    '信号与机器人': {
        'neuro': '脑机接口与神经信号', 'signal': '生理信号与可穿戴设备',
        'surgery': '手术与介入机器人', 'rehab': '康复与辅助技术',
    },
    '生物医学': {'omics': '组学与细胞生物学', 'drug': '药物发现与治疗'},
    '通用方法': {'trust': '可信与鲁棒 AI', 'dataset': '数据集与基准', 'other': '其他'},
}
LABELS = {k: label for group in TOPICS.values() for k, label in group.items()}
