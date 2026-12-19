"""Title-based medical relevance filter.

A title is kept when it matches a STRONG pattern (high precision), or at least
two distinct WEAK patterns.  EXCLUDE patterns remove known false positives
(e.g. "fault diagnosis", "model surgery", "visual genome").  A manual list of
titles (data/exclude_titles.txt) handles the remaining edge cases.
"""
import re

I = re.IGNORECASE

STRONG_I = [
    # general
    r'\bmedic(al|ine|ines|ation|ations|ally)\b', r'biomedic', r'\bclinic(al|ian|ians|s)?\b', r'\bpatients?\b', r'\bhospital', r'\bhealth ?care\b',
    r'\b(mental|public|digital|global|maternal|child|women.s|sexual|reproductive|oral|population|personal|behavio(u)?ral|community|cardiovascular|planetary) health\b',
    r'\bhealth (record|data|outcome|literacy|misinformation|question|information|condition|risk|coach|insurance|equit|dispar|monitor|track|intervention|sensing|behavio|care|system|worker|professional|communication|advice|related|consult|management|status|assessment|survey|forum|app|technolog|agent|assistant|bench|equity)',
    r'\bdiseases?\b', r'\bdisorders?\b', r'differential diagnos', r'diagnostic (accuracy|reasoning|dialogue|conversation|imaging|test|decision|error)', r'\bmedically\b',
    r'\bradiolog', r'\bradiograph', r'\bradiotherap', r'radiation (therapy|oncology|dose)', r'\boncolog', r'\btumou?rs?\b', r'\bcancers?\b', r'carcinom', r'\blesions?\b',
    r'\bgliom', r'glioblastom', r'\bmelanom', r'lymphom', r'leuka?emi', r'\bmetastas', r'\bmetastatic',
    r'magnetic resonance imag', r'computed tomograph', r'\bultrasound', r'sonograph', r'echocardiog', r'\bmammogra', r'\bchest (x-?rays?|radiograph|ct)', r'\bfundus', r'\bretina(l)?\b', r'\bophthalm', r'\bglaucoma', r'retinopath',
    r'\bdermatolog', r'dermoscop', r'skin (lesion|cancer|disease|condition)', r'\bendoscop', r'colonoscop', r'laparoscop', r'arthroscop', r'bronchoscop', r'\bpolyps?\b', r'histopath', r'\bpatholog(y|ist|ists|ies)\b', r'cytopath', r'\bcytolog', r'hematopath',
    r'whole[- ]slide', r'immunohisto', r'\bhistolog', r'\bnucle(i|us) (segment|detect|instance|classif)', r'\bmitos', r'\bsurg(ery|eries|ical|eon|eons)\b', r'\banatomical\b', r'(normal|human|patient|organ|cardiac|brain|surgical) anatomy', r'anatomy[- ](grounded|aware|guided|prior)', r'\bmulti-?organs?\b', r'\borgans? (segment|at risk|allocation|transplant|delineation|localization)',
    r'\bpan-organ', r'neuroimag', r'\bbrain (tumou?r|mri|imag|lesion|disease|disorder|network|age|connect|signal|decod|activit|structur|segment|atrophy|aging|recording|-to-text|to text|encoding model|response)',
    r'electronic health', r'health records?', r'clinical notes?', r'\bintensive care', r'\bsepsis', r'\breadmission', r'(emergency|clinical|patient|medical|ed) triage', r'discharge summar', r'\bcomorbid',
    r'electrocardiog', r'electroenceph', r'electromyog', r'photoplethysmog', r'\bbiosignals?\b', r'\bphysiological (signal|data|sensing|time|measure|monitor|state|response|waveform)',
    r'heart (rate|failure|disease|sound|murmur|attack)', r'blood (pressure|glucose|test|cells?|vessels?|flow)', r'\bglucose', r'\bdiabet', r'\bsleep (stag|apnea|apnoea|disorder|monitor|quality|foundation|signal|data|record|health|scor|study|event)',
    r'\bdrugs?\b', r'\bpharmac', r'therapeutic', r'\btherap(y|ies|ist|ists)\b', r'psychotherap', r'clinical trial', r'\bvaccin', r'antibiotic', r'antimicrobial', r'\bprescri(ption|bing)', r'\bdosing\b', r'\bdosage', r'radiation dose', r'dose (prediction|calculation|distribution)',
    r'\bgenom(e|es|ic|ics)\b', r'gene expression', r'gene regulat', r'single[- ]cell', r'\bscRNA', r'transcriptom', r'\bmulti-?omic', r'\bomics\b', r'proteomic', r'metabolom', r'epigen', r'\bbiomarkers?\b', r'genetic (variant|disease|disorder|risk)', r'variant (call|effect|interpret|pathogen)',
    r'\bepidemi', r'\bpandemic', r'\bcovid', r'sars-cov', r'infectious', r'disease outbreak', r'\bpathogen', r'\bbacteri', r'microbiom', r'\bmalaria', r'\bdengue', r'\binfluenza', r'tubercul',
    r'\bdepress(ion|ive)\b', r'\bsuicid', r'\banxiety (disorder|detect|symptom)', r'psychiatr', r'counsel(l)?ing', r'motivational interviewing', r'(mental|psychological|emotional|psychosocial|patient|student mental) well-?being', r'well-?being (support|intervention|app|chatbot|counsel)', r'self-harm\b', r'eating disorder', r'substance (use|abuse)', r'\baddiction', r'\bopioid', r'emotional support', r'psychological (distress|disorder|support|health|counsel|intervention|well|assessment|crisis)', r'cognitive behavio(u)?ral', r'\bloneliness',
    r'alzheimer', r'parkinson', r'\bdementia', r'\bautis(m|tic)', r'\bepilep', r'\bseizure', r'schizophren', r'bipolar disorder', r'cognitive (impairment|decline)', r'neurodegener', r'\bneurological', r'neurodevelopment', r'\bstroke (patient|lesion|rehab|outcome|risk|predict|survivor)', r'\bischemi', r'brain-computer interface', r'neuroprosthe', r'\bintracranial',
    r'\bcardiac', r'\bcardio', r'arrhythm', r'\batrial\b', r'coronary', r'\bvascular\b', r'\bvessel (segment|extract|tree)', r'\baneurysm', r'\bliver\b', r'\bhepat', r'\bkidney (disease|stone|tumou?r|segment|function|injur)', r'\brenal\b', r'\blungs?\b', r'pulmonary', r'pneumon', r'\bbreast', r'\bprostat', r'colorectal',
    r'\bpancrea(s|tic)', r'\bthyroid', r'\bspin(e|al) (segment|surg|imag|cord|ct|mri|motion|disease|deformit)', r'\bvertebra', r'\bfractures? (detect|classif|segment|predict|diagnos)', r'\b(rib|bone|hip|wrist|femur) fracture', r'\bosteo', r'orthop(a)?edic', r'\bdental\b', r'\bteeth\b', r'\btooth\b', r'intraoral', r'orthodont', r'\bbones? (age|fractur|segment|density|marrow|tumou?r|scan|lesion|metasta|mineral)', r'\b(ankle|hip|femur|skull|pelvic|knee) (bone|joint|mri|x-?ray|replacement|osteo)',
    r'\brehabilitat', r'\bprosthe(sis|ses|tic|tics)\b', r'\bexoskeleton', r'\bcatheter', r'needle (insertion|steering|biopsy|tracking|placement)', r'\bbiopsy', r'capsule (endoscop|robot)', r'\bstents?\b', r'\bwheelchair', r'assistive (robot|feeding|device)', r'\borthos(is|es)\b',
    r'\bpregnan', r'\bprenatal', r'\bfetal\b', r'\bfetus', r'infant (care|health|mortality|cry|pose|brain|motor|movement|monitor|sleep)', r'\bneonat', r'\bpreterm', r'\bp(a)?ediatric', r'family caregiv', r'caregiv(er|ers|ing) (of|for) (patient|people with|older|person)', r'caregiver burden', r'\bnurs(e|es|ing)\b', r'\bphysicians?\b', r'\bdoctors\b', r'\b(ai|llm|virtual|digital|robot) doctors?\b', r'doctor[- ](patient|agent|llm)', r'\bdoctor\b.*\b(patient|diagnos|consult)', r'\bclinicians?\b', r'pharmacist', r'radiologist', r'\bdentist',
    r'\bsymptoms?\b', r'\ballerg', r'\bnutrition', r'\bobesity', r'\bdietary', r'physical activit', r'\bfall (detection|risk|prevention)', r'\bfrailty', r'\bwounds?\b', r'chronic (pain|disease|illness|condition)', r'\bpain (assess|detect|estimat|recogn|management|intensity)',
    r'pubmed', r'medqa', r'bioasq', r'\bbio-?nlp', r'biolog(y|ical) imag', r'\bcells? (segment|track|imag|detect|count|type|classif|morpholog|painting|lineage|state|perturb)', r'\bcell-imag', r'\borganoid', r'spatial(ly)? (transcriptom|omics|resolved|proteom|multi-omic)', r'virtual staining', r'stain (normaliz|transfer)', r'\bmicroscop(y|ic) (imag|data|video|segment)', r'light[- ]field microscop', r'fluorescence microscop', r'\bmicroscopy\b',
    r'\bdysarthri', r'\baphasi', r'\bstutter', r'voice disorder', r'pathological speech', r'atypical speech', r'\bcough', r'\brespiratory', r'lung sound', r'auscultat', r'hearing (loss|aid|impair)', r'\btinnitus', r'\bcochlear',
    r'\btremor', r'motor impair', r'(intellectual|developmental) disabilit', r'traditional chinese medicine', r'\bvital signs?', r'\bmortality (predict|risk)', r'survival (analysis|predict|prognos|model|outcome)', r'\b(lab|laboratory) (test|result)', r'virtual (patient|standardized patient)', r'standardized patients?',
    r'\bgastr(o|ic)\b', r'\bgastro', r'\bstomach', r'esophag', r'oesophag', r'\bbladder', r'\buterus', r'\bovar(y|ian)', r'\bcervix', r'\bcervical (cancer|spine|cytolog|lesion)', r'\bplacent', r'\bembryo', r'\bivf\b', r'\bsperm (cell|morpholog|motil|analy)', r'\boocyte',
    r'menstrua', r'menopaus', r'contracepti', r'\bhiv\b', r'\belderly care', r'older adults? (with|health|care|fall)', r'assisted living', r'telehealth', r'telemedic', r'\bmhealth', r'\bpatient-', r'\bbiomed\b', r'\bbiomedicine',
    r'\bangiograph', r'\bstenos', r'\bcolon(oscop|ic|\b)', r'\bnodule', r'\bthorax', r'\bthoracic', r'\babdominal', r'\bpelvic', r'\bprostate', r'\bmyocard', r'\bventric', r'\bglands?\b', r'\bcholec', r'\bappendic', r'\bhernia', r'\bmeningioma', r'\bnasopharyn', r'\boral (cancer|cavity|lesion|scan|disease)',
    r'\bcataract', r'\bkeratitis', r'\buveitis', r'\bmacular', r'\bdiabetic', r'\binsulin', r'\bhypertension', r'\bhemorrhag', r'\bhaemorrhag', r'\bthromb', r'\bembolism', r'\bsclerosis', r'\barthritis', r'\brheumat', r'\bpsoriasis', r'\beczema', r'\bacne\b',
    r'\badverse (drug|event|reaction)', r'\bpharmacovigil', r'\bmedication', r'\bhealth\b.*\b(llm|language model|agent|chatbot|assistant)', r'\b(llm|language model|agent|chatbot|assistant)s?\b.*\bhealth\b',
    r'\bclinical', r'\bbiopsies', r'\bhealthy (aging|ageing|eating|living)', r'\bhealth\b',
    r'\bsurvival\b.*\b(cancer|patient|clinical|histo|patholog|multimodal|genomic|tumou?r|wsi|slide)', r'\b(cancer|patient|clinical|histo|patholog|multimodal|genomic|tumou?r|wsi|slide)\b.*\bsurvival\b',
    r'\bemergency (department|medicine|room)', r'\boperating room', r'\bwards?\b.*\b(patient|hospital)', r'\binpatient', r'\boutpatient', r'\bmedical-',
    r'\bneural decoding', r'\bspike sorting',
    r'\bantibod',  r'\bprotein-ligand', r'\bbinding affinit', r'\bdrug-',
    r'\bcrispr\b', r'\bdna\b', r'\brna\b', r'\bgenes?\b', r'\bgenotyp', r'\bphenotyp', r'\bmutation(s)? (signature|burden)', r'somatic mutation', r'\bperturbation (response|predict|experiment|model).*\b(cell|gene|transcript)', r'\b(gene|genetic|cellular|cell) perturbation',
]

# Case-sensitive (acronyms / model-name prefixes)
STRONG_CS = [
    r'\bf?MRIs?\b', r'\bCT\b', r'\bCTs\b', r'\bCBCT\b', r'\bPET\b(?!s)', r'\bSPECT\b', r'\bOCTA?\b', r'\bWSIs?\b', r'\bH&E\b', r'\bECGs?\b', r'\bEKG\b', r'\bEEGs?\b', r'\biEEG\b', r'\bsEEG\b', r'\bMEG\b', r'\bPPG\b', r'\brPPG\b', r'\bfNIRS\b',
    r'\bEHRs?\b', r'\bICU\b', r'\bMIMIC(-I+V?|-CXR|-IV)?\b', r'\bICD(-\d+)?\b', r'\bUMLS\b', r'\bSNOMED', r'\bCXRs?\b', r'\bX-?[Rr]ays?\b', r'\bBCIs?\b', r'\bPTSD\b', r'\bADHD\b', r'\bHIV\b', r'\bTCM\b', r'\bSOAP notes?\b', r'\bscRNA', r'\bDNA\b', r'\bRNA\b', r'\bmRNA\b',
    r'\bMed[A-Z]', r'\bMed-[A-Z]', r'\bBioMed', r'\bClin[A-Z]', r'\bRad[A-Z][A-Za-z]', r'\bPath(Chat|GPT|LLM|CLIP|Agent|Bench|Gen|VLM|ology)', r'\bSurg[A-Z]', r'\bDerm[A-Z]', r'\bOphth', r'\bCheX', r'\bECG-', r'\bEEG-', r'\bfMRI-', r'\bCT-', r'\bMRI-', r'\bHealth[A-Z]', r'\bMedi[A-Z]', r'\bTherap',
]

# Weak: ambiguous terms (kept only if a second distinct medical hit exists)
WEAK_I = [
    r'\bdiagnos', r'\bprognos', r'\btreatment', r'\bbrain\b', r'\bcells?\b', r'\btissues?\b', r'\borgans?\b', r'\bbones?\b', r'\bspine\b', r'\binfant', r'\bsleep', r'\bmental\b', r'\banxiety', r'\bstress\b', r'\bemotion', r'\bwearable', r'\bphysiolog', r'\bmicroscop', r'\bmortality', r'\bsurvival\b', r'\bfitness', r'\bmolecul', r'\bprotein', r'\bchemi', r'\bbiolog', r'\bneur(o|al)\b', r'\bvirus', r'\bimmun', r'\bpain\b', r'\bfood\b', r'\bdiet\b', r'\belderly', r'\bolder adults?', r'\baging', r'\bageing', r'\bcare\b', r'\bscreening', r'\bdisabled', r'\bblind', r'\bdeaf', r'\bvisual(ly)? impair', r'\baccessib', r'\bgait\b', r'\bposture', r'\bbody\b', r'\bhuman motion', r'\bpose\b', r'\bmedi',
]

EXCLUDE = [
    r'fault diagnos', r'failure diagnos', r'(root[- ]cause|error|bug|incident|anomaly) diagnos', r'diagnos(e|es|is|ing|tic) (of |for )?(the )?(llms?|models?|neural|networks?|transformers?|agents?|failures?|bias|bugs?|errors?|reasoning|code|software|systems?|performance|training|optimization|benchmark|probe|tool)', r'diagnostic (benchmark|dataset|suite|probe|tool|evaluation|framework|test) for (llm|model|language|vision|multimodal|spatial|reasoning|code)',
    r'brain-?inspired', r'brainstorm', r'structural health', r'health monitoring of (bridge|struct|machin)', r'\bbattery', r'state[- ]of[- ]health', r'(machine|code|software|repository|network|system|model|vehicle|bearing|equipment|server|cluster|cloud) health', r'industrial prognos', r'prognostics and health management',
    r'\bplant (disease|patholog|health|phenotyp)', r'\bcrops?\b', r'\bleaf\b', r'agricultur', r'(average|heterogeneous|conditional|individual(ized)?|distributional|causal|dynamic) treatment effects?', r'\btreatment effects?\b',
    r'(gradient|spectral|model|network|knowledge|neural|weight|parameter|representation|activation|attention|head|layer|token|feature|llm|vision transformer|transformer|circuit|memory|embedding) surgery', r'^surgery\b', r'surgical (fine-?tun|edit|precision|strike|removal of)',
    r'pathological (curvature|optimi|example|case|behavio|loss|landscape|function)', r'\bdrug traffick', r'\bdoctoral', r'x-?ray (security|baggage|prohibited|inspection|luggage|astronom|telescope|scatter|contraband|crystallograph|diffraction|binar|pulsar)', r'prohibited item', r'contraband', r'(baggage|luggage) (screening|inspection)', r'\bgalax', r'astronom', r'cosmolog', r'x-?ray (of|into) (the )?(llm|model|neural|transformer)',
    r'\bmalware', r'computer virus', r'\bvirus infection attack', r'(language|llm|model|lm|text|neural|network) patholog', r'cellular automat', r'cellular network', r'cell-free', r'(fuel|solar|battery|memory|flash|sram|dram) cells?', r'cell (tower|phone|site)s?', r'\bcells? (in|of) (a )?(table|spreadsheet|grid)', r'table cells?', r'spreadsheet', r'\bgrid cells?\b',
    r'genetic (algorithm|program|operator|crossover|programming)', r'textual genes', r'\bsleep(ing)? (mode|state)\b', r'sleep-like', r'wake-sleep', r'sleeper', r'\bsleeping (reinforcement|agent|beauty)', r'oracle bones?', r'bone soup', r'visual genome', r'\bdream',
    r'\bpain point', r'pain in the neck', r'\bsales\b', r'\bstock (market|price|return)', r'financ', r'\bknee-deep', r'\bwhale', r'\bcolonel\b', r'kidney exchange', r'\bpandemic-compatible', r'backdoor pandemic', r'tree mortality', r'insurance (fraud|claim)', r'context anxiety',
    r'skeleton[- ]based', r'\bhand (pose|mesh|object)', r'\bhuman (pose|mesh|body) (estimat|recover|reconstruct|generat)', r'\bcytoskeleton', r'graph counselor',
    r'\bdocking (station|robot)', r'drug(s)? (of|in) fiction', r'\bdreambooth', r'\bpet (image|cat|dog|animal)', r'\bpets\b', r'fracture (mechanic|surface|simulation|pattern)', r'reassembl', r'fractured (object|surface)',
    r'organ(ic|iz|is)', r'microscope\b', r'under the microscope', r'\bhealthy (training|learning|optimi|gradient|model|network)', r'symptom of', r'is a symptom', r'scheming',
    r'(soft|robot|robotic) skin\b', r'skin (texture|rendering|deformation|weight|binding|ning)', r'\btriage (for|of) (llm|model|agent|skill|bug|issue)',
    r'\bdna (of|for) (llm|model|agent|code)', r'model dna', r'(llm|model|neural|network|agent)s? (dna|genome|gene)', r'^dna:', r'\bgenes? (of|in) (llm|model|neural|network|transformer)',
    r'\bresidual\b.*\bstreams?\b.*\bgenes?\b', r'semantic surgery', r'brain surgeon', r'brain surgery', r'optimal brain', r'(transmission )?electron microscop', r'microstructure', r'industrial', r'reasoning patholog', r'lesioned (language )?model', r'latent surgery', r'information surgery', r'dna (data )?storage', r'\bids channel', r'particle beam', r'suction health', r'style nursing', r'(distributional|vocabulary|scene|geometric) surgery', r'surgery for model', r'x-?ray vision', r'ar x-?ray', r'holotomograph', r'laminograph', r'fluorescence ghost', r'wheelchair tennis', r'neuroscience-inspired',
]

HARD_EXCLUDE = [r'\bindustrial', r'prohibited (item|object)', r'contraband', r'(baggage|luggage)', r'x-?ray security', r'security (x-?ray|inspection|screening)']
_hard = re.compile('|'.join('(?:%s)' % p for p in HARD_EXCLUDE), I)

_strong_i = re.compile('|'.join('(?:%s)' % p for p in STRONG_I), I)
_strong_cs = re.compile('|'.join('(?:%s)' % p for p in STRONG_CS))
_weak = re.compile('|'.join('(?:%s)' % p for p in WEAK_I), I)
_exc = re.compile('|'.join('(?:%s)' % p for p in EXCLUDE), I)


def hits(title):
    t = _exc.sub(' ', title)
    s = [m.group(0) for m in _strong_i.finditer(t)] + [m.group(0) for m in _strong_cs.finditer(t)]
    w = [m.group(0) for m in _weak.finditer(t)]
    return s, w


def is_medical(title):
    if _hard.search(title):
        return False
    s, w = hits(title)
    if s:
        return True
    return False  # weak-only titles are not enough


def excluded_by_rule(title):
    return bool(_exc.search(title))
