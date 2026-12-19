"""Assign each medical paper to one category, using ordered title rules (first match wins).

Domain categories come before method categories, so e.g. an LLM paper about
mental health lands in "Mental Health" and a federated segmentation paper lands
in "Segmentation".
"""
import re

I = re.IGNORECASE

# (key, English name, Chinese name, regex)
CATEGORIES = [
    ('report', 'Medical Report Generation', '医学报告生成',
     r'report (generation|writing|summari)|generat\w* (\w+ ){0,3}reports?\b|radiology reports?|findings generation|\bRRG\b|automated reporting|\breporting\b(?!.*bias)|report[- ]level|ECG reports?|ct reports?|(?<!self-)\breports?\b|report (evaluation|quality|metric)'),
    ('mental', 'Mental Health & Psychiatry', '心理健康与精神疾病',
     r'\bmental|depress|suicid|anxiety|psychiatr|counsel|psychotherap|therapist|emotional support|well-?being|\bPTSD\b|self-harm|eating disorder|substance (use|abuse)|addiction|opioid|loneliness|schizophren|bipolar|\bADHD\b|autis|psycholog|motivational interviewing|cognitive behavio|\bCBT\b|crisis|stress (detection|level|recogn)|personality disorder|reframing|(music|art|dance) therapy|emotion(al)? (distress|regulation)|stigma'),
    ('surgery', 'Surgery, Endoscopy & Interventional Robotics', '手术、内镜与介入机器人',
     r'surg|endoscop|endomicroscop|laparoscop|colonoscop|arthroscop|bronchoscop|cholec|operating room|intra-?operative|interventional|catheter|needle|biopsy|(laser|tumou?r|cardiac|thermal|radiofrequency|volumetric|microwave) ablation|ablation (catheter|zone|therapy)|suture|trocar|endovascular|guidewire|continuum (robot|manipulator)|microrobot|magnetic (micro|nano|actuat|navigat|capsule)|capsule (endoscop|robot|chain)|robotic capsule|medical robot|servo|robot(ic)?[- ]assisted|robotic (ultrasound|echocardiograph|palpation|laser)|(ultrasound|echocardiograph)\w* .*robot|robot\w* .*(ultrasound|echocardiograph)|tele-?operated .*(ultrasound|surg)|\bsurgical\b|da vinci|instrument (segment|track|detect)|tool[- ]tissue|soft tissue (manipul|deform)|tissue (retract|manipul)|vitreoretinal|surgical simulat|surgical (training|education|skill)|cochlear implant (insert|robot)'),
    ('rehab', 'Rehabilitation, Prosthetics & Assistive Technology', '康复、假肢与辅助技术',
     r'exoskeleton|prosthe|rehabilitat|wheelchair|assistive|orthos[ie]s|wound care|patient transfer|feeding|gait (train|assist|rehab|analy|impair)|motor (assess|recover|impair|function)|stroke (patient|survivor|rehab)|spinal cord injur|amputee|myoelectric|neurorehab|hearing (aid|loss|impair)|cochlear|tinnitus|visual(ly)? impair|blind (people|users|individuals)|low vision|elderly assist|wound (care|dressing|redressing)|caregiving robot|nursing(-care)? robot|care robot'),
    ('neuro', 'Brain Decoding, BCI & Neural Signals', '脑解码、脑机接口与神经信号',
     r'\bfMRI|\bEEG|\biEEG|\bsEEG|\bMEG\b|\bECoG|electroenceph|electrocorticog|\bBCIs?\b|brain-computer|brain[- ]to[- ]|brain (decod|signal|activit|encod|response|connect|network|graph|recording|dynamics)|neural (decoding|speech|recording|population|spik|signal)|\bspike|neuron(al)? (activit|population|recording)|\bfNIRS|\bSSVEP|motor imagery|neuroprosthe|connectom|neural (encoding|representations? of)|visual (cortex|stimul)|seizure|epilep|\bTMS\b|neurofeedback|intracranial (eeg|recording|electrode|neural)|stereo-?EEG'),
    ('signal', 'Physiological Signals & Wearable Health', '生理信号与可穿戴健康',
     r'\bECGs?\b|\bEKG\b|electrocardiog|\bPPG\b|\brPPG|photoplethysmog|physiological (signal|data|time|measure|sensing|monitor|waveform|state)|remote physiolog|biosignal|wearable|\bsleep|heart (rate|sound|murmur|rhythm)|blood pressure|\bglucose|\bCGM\b|respiratory (sound|rate|disease|monitor|signal)|\bcough|auscultat|lung sound|vital sign|\bEMG\b|\bsEMG|electromyog|cardiotocograph|ballistocardio|arrhythm|atrial fibrillation|\bAF\b detect|mm-?wave|radar|wi-?fi|smartwatch|accelerometer|\bIMU\b|earbud|(remote|mobile|wearable|passive|contactless|non-contact|acoustic|ubiquitous) sensing|\bsensors?\b|activity recognition|fatigue|speech (biomarker|disorder|patholog)|dysarthri|aphasi|stutter|voice (disorder|patholog)|pathological speech|atypical speech|speech-based|from speech|infant cry|\bfall (detection|risk|prevention)'),
    ('pathology', 'Computational Pathology', '计算病理',
     r'patholog|histopath|histolog|whole[- ]slide|\bWSIs?\b|\bH&E\b|\bIHC\b|immunohisto|cytolog|cytopath|\bnucle(i|us)\b|\bgland|\bmitos|\bstain|tumou?r microenvironment|tissue (microarray|slide|image)|multiple instance learning|multi-instance|\bMIL\b|gigapixel|hematopath|bone marrow|blood (cell|smear)|\bcells? (segment|detect|count|classif)'),
    ('publichealth', 'Public Health & Epidemiology', '公共卫生与流行病学',
     r'epidemi|pandemic|covid|sars-cov|outbreak|infectious|vaccin|\bHIV\b|malaria|influenza|dengue|tubercul|public health|population health|global health|health misinformation|misinformation|health equity|disparit|social determinant|health (coverage|policy|insurance|access)|non-pharmaceutical|contact tracing|disease (spread|surveillance|forecast)|surveillance|underserved|low-resource (setting|countr)|community health|maternal (health|care)|child (health|mortality)'),
    ('drug', 'Drug Discovery, Therapeutics & Treatment Planning', '药物发现、治疗与治疗规划',
     r'\bdrugs?\b|pharmac|antibod|antigen|therapeutic|protein-ligand|binding (affinit|site|pocket)|ligand|\bDDI\b|drug-drug|\bADMET|toxicit|molecul(e|es)\b|molecular (design|generation|property|properties|docking|graph|representation|optimi|dynamics|conformation)|peptide|\bmRNA (design|vaccine)|\bdocking|compound|kinase|inhibitor|medication recommend|polypharm|adverse drug|pharmacovigil|dose (finding|response)|\bdosing|treatment (recommend|plan|optimi|effect)|clinical trial|precision medicine|chemotherap|radiotherap|radiation therapy|brachytherap|treatment response'),
    ('omics', 'Genomics, Omics & Cell Biology', '基因组、组学与细胞生物学',
     r'genom|\bgenes?\b|gene (expression|regulat|set|function|ontolog)|\bDNA\b|\bRNA\b|\bmRNA|microRNA|\bmiRNA|lncRNA|single[- ]cell|\bscRNA|(?-i:\bsc[A-Z])|omics|transcriptom|proteom|metabolom|epigen|methylation|chromatin|\bCRISPR|\bvariants?\b|mutation|\bSNPs?\b|\bGWAS|genotyp|phenotypic (response|screen)|cell(ular)? phenotyp|cell (type|state|fate|painting|perturb|line|lineage|morpholog|atlas)|(gene|genetic|cell|cellular|chemical|transcriptional|drug|crispr) perturbation|perturbation (response|effect|prediction|screen|model)|virtual cell|microbio|metagenom|viral|virus|bacteri|pathogen|organoid|microscop|enhancer|promoter|splicing|codon|nucleotide|sequencing|\bseq\b|-seq\b|biosynthetic|ancestry|polygenic|tumou?r (phylogen|evolution|heterogeneity)|copy number|protein (function|structure|interaction|language)|\bPPI\b|biological (sequence|network|pathway)|bioinformatic|neuron (tracing|reconstruction|morpholog)'),
    ('ehr', 'EHR, Clinical Prediction & Decision Support', '电子病历、临床预测与决策支持',
     r'\bEHRs?\b|\bEMRs?\b|electronic (health|medical)|health records?|medical records?|\bICU\b|intensive care|sepsis|mortality|readmission|survival|length of stay|clinical (risk|outcome|event|prediction|decision|deterioration|time[- ]series|data|tabular|trajector|pathway|workflow|support)|risk (prediction|score|stratif|assessment)|early (warning|prediction|detection of (sepsis|deterioration))|deterioration|patient (trajector|outcome|representation|similarity|stratif|monitor)|disease progression|progression model|irregular(ly)?[- ]sampled|time[- ]series|longitudinal (ehr|record|patient|clinical|health|data|cohort)|triage|\bdosing|treatment|comorbid|hospital|emergency (department|room)|health (data|management|monitor|predict|risk|coach|track|record)|personal health|lab(oratory)? (test|value|result)|clinical (scoring|score)|organ (allocation|transplant)|tabular|decision[- ]making|decision trees?|\bMDT\b|multi-?disciplinary'),
    ('segmentation', 'Segmentation', '分割',
     r'segment|\bSAM\d?\b|\bSAM-|delineat|contour|parcellat'),
    ('registration', 'Registration', '配准',
     r'registration|\balignment of (images|scans)|deformable (image )?(alignment|matching)'),
    ('reconstruction', 'Reconstruction & Image Enhancement', '重建与图像增强',
     r'reconstruct|denois|super-?resolution|artifact|undersampl|accelerat\w* (mri|mr|imaging|acquisition)|compressed sensing|low-?dose|low-?count|sparse-?view|limited-?angle|inverse problem|harmoniz|restoration|deblur|motion correction|(image|quality|contrast|low-light) enhancement|unroll|computational (mri|imaging)|\bk-space|parallel imaging|quantitative (mri|mapping)|beamform|\bCBCT|cone-?beam|neural (attenuation|radiance) field|gaussian splatting|\bINR\b|implicit neural|imaging physics|phase retrieval|speed of sound|photoacoustic'),
    ('synthesis', 'Image Synthesis, Generation & Augmentation', '图像合成、生成与数据增强',
     r'(image|video|volume|scan|mri|mr|ct|x-?ray|pet|3d|data|sample|pathology|histolog|lesion|tumou?r|anatom|organ|cell|ultrasound|retinal|fundus|skin|dermoscop|endoscop|surgical|vessel|brain|medical)\w*\s(\w+\s){0,2}(synthes|generat)|(synthes|generat)\w*\s(\w+\s){0,3}(image|video|volume|scan|mri|mr|ct|x-?ray|pet|3d|data|sample|lesion|anatom)|diffusion(?![- ](weighted|mri|tensor|imaging|mr\b))|\bGANs?\b|counterfactual|inpaint|virtual staining|world model|augmentation|image editing|synthetic (data|image|ct|mri)|(image|modality|domain|cross-modal|mr|mri|ct|pet|style|stain|unpaired)[- ]to[- ]|(image|modality|domain|unpaired|cross-modality) translation|translat\w* (mri|ct|pet|image)|flow matching|schr.dinger bridge'),
    ('vlm', 'Medical Vision-Language & Multimodal LLMs', '医学视觉-语言与多模态大模型',
     r'vision[- ]language|\bVLMs?\b|\bLVLMs?\b|\bMLLMs?\b|multimodal (large )?language model|multi-modal (large )?language model|multimodal llm|\bVQA\b|visual question|\bCLIP\b|-CLIP|CLIP-|image-text|text-image|visual grounding|grounding|caption|vision-?llm|visual instruction|multimodal reasoning|visual reasoning|multimodal (agent|model|reward|large|foundation|llm|benchmark|instruction)|vision-language-action|\bGPT-4V|omni|\bLMMs?\b'),
    ('llm', 'Medical LLMs, Agents & Reasoning', '医学大语言模型、智能体与推理',
     r'\bLLMs?\b|language models?|\bGPT|chatgpt|\bagents?\b|agentic|chatbot|question[- ]answering|\bQA\b|dialog|conversation|consultation|reasoning|retrieval-augmented|\bRAG\b|hallucinat|instruction|prompt|fine-?tun|alignment|preference|red[- ]?team|jailbreak|safety|reinforcement learning|\bRL\b|chain-of-thought|\bLoRA\b|low-rank adaptation|knowledge (injection|editing|gap)|benchmark(ing)? (large|llm|language)|patient[- ](simulat|agent)|\b(ai|llm|virtual) doctor|standardized patient|multi-?agent|\bexam(s|ination)?\b|licens|USMLE|medqa'),
    ('nlp', 'Clinical & Biomedical NLP', '临床与生物医学自然语言处理',
     r'\bNER\b|named entity|entity|relation extraction|extraction|\bICD\b|coding|summari|clinical notes?|discharge|\btext|corpus|corpora|de-?identif|anonymi|simplif|lay |plain language|literature|pubmed|biomedical (nlp|language|text)|\bBERT|ontolog|terminolog|\bUMLS|SNOMED|knowledge graph|lexic|linguistic|language|speech|machine translation|machine reading|(text|literature|document|evidence) retrieval|\bwords?\b|sentence|narrative|social media|\bposts\b|forum|reddit|tweet|\bnotes\b|questionnaire|interview transcript|(?<!image )retrieval|\bKGs?\b|KGQA|Q&A|medical codes?|code tokeniz|document|fact-?check'),
    ('foundation', 'Foundation Models & Multimodal Representation Learning', '基础模型与多模态表征学习',
     r'foundation model|multi-?modal (fusion|learning|binding|understanding|representation)|modalit(y|ies)|pre-?train|self-?supervised|contrastive|representation learning|generalist|universal|large[- ]scale (model|pretrain)|scaling|masked (image|autoencod)|\bMAE\b|transfer learning|in-context'),
    ('trust', 'Trustworthy & Robust AI: Fairness, Privacy, Generalization & Explainability', '可信与鲁棒AI：公平、隐私、泛化与可解释',
     r'fair|bias|privacy|private|federated|robust|uncertain|calibrat|explain|explanation|interpretab|out-of-distribution|\bOOD\b|domain (shift|adaptation|generali)|test-time|shortcut|spurious|trust|reliab|conformal|adversarial|attack|watermark|unlearn|equit|safety|audit|accountab|transparen|ethic|regulat|governance|evaluation (of|framework)|deployment|monitoring|continual|incremental|noisy label|label noise|missing modalit|incomplete'),
    ('dataset', 'Datasets & Benchmarks', '数据集与基准',
     r'dataset|benchmark|challenge|corpus|database|cohort|data resource|open-source|large-scale (data|collection)'),
    ('shape', 'Shape Modeling, Atlases & Digital Twins', '形状建模、图谱与数字孪生',
     r'\bshapes?\b|\bmesh|atlas|template|morpholog|morphometr|geometr|point cloud|surface|cortical|cortex|sulc|vascular|vessel|arter(y|ies|ial)|digital twin|biomechan|hemodynamic|biometr|normative|elastograph|wave inversion'),
    ('diagnosis', 'Diagnosis, Detection & Classification', '诊断、检测与分类',
     r'diagnos|detect|classif|screening|grading|recogn|prognos|predict|estimat|assess|identif|discover|localiz|anomal|abnormal|lesion|tumou?r|cancer|disease|nodule|fracture|retinopath|glaucoma|alzheimer|parkinson|dementia|cardiac|ultrasound|x-?ray|\bMRI|\bCT\b|mammogra|dermat|skin|fundus|retina|ophthalm|dental|tooth|landmark|measurement|quantif|tracking|track|motion|keypoint|pose|depth|3d|video|image|imaging|vision|visual'),
    ('hci', 'Human-Centered Health & Interaction Design', '以人为中心的健康与交互设计',
     r'design|co-?design|user|interview|perspective|experience|participat|stakeholder|caregiv|self-?track|personal informatics|\bVR\b|virtual reality|augmented reality|\bAR\b|\bXR\b|haptic|interface|interaction|\btools?\b|\bapps?\b|technolog|stud(y|ies)|people with|community|communication|education|training|support|care\b|practice|families|parents|children|youth|adolescent|women|patient|health|clinic|nurse|wellness|body|bodies|menstrua|pregnan|fertility|menopaus|chronic|disabilit'),
]

COMPILED = [(k, en, zh, re.compile(rx, I)) for k, en, zh, rx in CATEGORIES]
OTHER = ('other', 'Others', '其他')
ORDER = [c[0] for c in CATEGORIES] + ['other']
NAMES = {k: (en, zh) for k, en, zh, _ in CATEGORIES}
NAMES['other'] = OTHER[1:]


def categorize(title):
    for k, en, zh, rx in COMPILED:
        if rx.search(title):
            return k
    return 'other'
