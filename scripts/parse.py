"""Parse cached proceedings pages (.cache/raw) and Crossref dumps (.cache/crossref)
into one list of papers: .cache/all_papers.json  (conf, year, title, url, track).

Usage: python3 scripts/parse.py
"""
import glob
import html
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
R = os.path.join(ROOT, '.cache', 'raw') + '/'
CR = os.path.join(ROOT, '.cache', 'crossref')
out = []

# ---------------------------------------------------------------- open-access pages
def clean(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = html.unescape(html.unescape(t))
    return re.sub(r'\s+', ' ', t).strip()
def add(conf, year, title, url, track=''):
    out.append(dict(conf=conf, year=year, title=clean(title), url=url, track=track))

# CVF: CVPR 2025/2026, ICCV 2025
for conf, year, f in [('CVPR', 2025, 'CVPR2025'), ('CVPR', 2026, 'CVPR2026'), ('ICCV', 2025, 'ICCV2025')]:
    h = open(R + f + '.html').read()
    for m in re.finditer(r'<dt class="ptitle"><br><a href="([^"]+)">(.*?)</a></dt>', h, re.S):
        add(conf, year, m.group(2), 'https://openaccess.thecvf.com' + m.group(1))

# MICCAI 2025/2026 (all papers are medical)
for year in (2025, 2026):
    h = open(R + f'miccai{year}.html').read()
    for m in re.finditer(r'&bullet; <b>(.*?)</b>.*?href="(/miccai-%d/[^"]+\.html)">Paper Information' % year, h, re.S):
        add('MICCAI', year, m.group(1), 'https://papers.miccai.org' + m.group(2))

# PMLR: ICML 2025 (v267), ICML 2026 (v306), UAI 2025 (v286), UAI 2026 (v337)
for conf, year, v in [('ICML', 2025, 267), ('ICML', 2026, 306), ('UAI', 2025, 286), ('UAI', 2026, 337)]:
    h = open(R + f'pmlr_v{v}.html').read()
    for m in re.finditer(r'<div class="paper">\s*<p class="title">(.*?)</p>.*?\[<a href="([^"]+\.html)">abs</a>\]', h, re.S):
        add(conf, year, m.group(1), m.group(2))

# NeurIPS 2025 (proceedings), 2026 (virtual site list)
h = open(R + 'nips2025_main.html').read()
for m in re.finditer(r'<a title="paper title" href="(/paper_files/paper/2025/hash/[^"]+-Abstract-([A-Za-z_]+)\.html)">(.*?)</a>', h, re.S):
    tr = {'Conference': 'Main', 'Datasets_and_Benchmarks_Track': 'Datasets & Benchmarks', 'Position_Paper_Track': 'Position'}.get(m.group(2), m.group(2))
    add('NeurIPS', 2025, m.group(3), 'https://papers.nips.cc' + m.group(1), tr)
h = open(R + 'neurips2026_virtual.html').read()
seen = set()
for m in re.finditer(r'<li><a href="(/virtual/2026/(?:poster|oral|spotlight)/\d+)">(.*?)</a></li>', h, re.S):
    if m.group(1) in seen: continue
    seen.add(m.group(1))
    add('NeurIPS', 2026, m.group(2), 'https://neurips.cc' + m.group(1))

# IJCAI 2025/2026, keep track sections
for year in (2025, 2026):
    h = open(R + f'ijcai{year}.html').read()
    parts = re.split(r'<div class="section_title">\s*<h3>(.*?)</h3>', h)
    for i in range(1, len(parts), 2):
        sec = clean(parts[i]); body = parts[i + 1]
        for m in re.finditer(r'<a class="title" href="(/proceedings/%d/\d+)">(.*?)</a>' % year, body, re.S):
            add('IJCAI', year, m.group(2), 'https://www.ijcai.org' + m.group(1), sec)

# ACL Anthology: main (long/short) + Findings
vols = {('ACL', 2025): ['2025.acl-long', '2025.acl-short', '2025.findings-acl'],
        ('ACL', 2026): ['2026.acl-long', '2026.acl-short', '2026.findings-acl'],
        ('EMNLP', 2025): ['2025.emnlp-main', '2025.findings-emnlp'],
        ('EMNLP', 2026): ['2026.emnlp-main', '2026.findings-emnlp'],
        ('NAACL', 2025): ['2025.naacl-long', '2025.naacl-short', '2025.findings-naacl']}
for (conf, year), vs in vols.items():
    h = open(R + f'ev_{conf.lower()}-{year}.html').read()
    for v in vs:
        track = 'Findings' if 'findings' in v else ('Short' if 'short' in v else 'Main')
        for m in re.finditer(r'<strong><a class=align-middle href=/(%s\.(\d+))/>(.*?)</a></strong>' % re.escape(v), h, re.S):
            if m.group(2) == '0': continue  # front matter
            add(conf, year, m.group(3), 'https://aclanthology.org/' + m.group(1) + '/', track)


# ---------------------------------------------------------------- Crossref
def load(f):
    f = os.path.join(CR, f.split('/', 1)[1]) if f.startswith('cr/') else f
    return [json.loads(l) for l in open(f)] if os.path.exists(f) else []
def npages(x):
    try:
        a, b = x.get('page', '').split('-'); return int(b) - int(a) + 1
    except Exception:
        return None
def add_cr(conf, year, items, keep=lambda x: True):
    seen = set()
    for x in items:
        t = clean((x.get('title') or [''])[0])
        if not t or not keep(x): continue
        if re.match(r'^(front matter|back matter|preface|table of contents|author index|index|welcome|message from|committee|organization|title page|copyright|keynote|invited talk|panel)\b', t, re.I): continue
        k = t.lower()
        if k in seen: continue
        seen.add(k)
        out.append(dict(conf=conf, year=year, title=t, url='https://doi.org/' + x['DOI'], track=''))
long_enough = lambda x: (npages(x) or 99) >= 5
add_cr('AAAI', 2025, load('cr/aaai2025.jsonl'), lambda x: x.get('volume') == '39' and long_enough(x))
add_cr('AAAI', 2026, load('cr/aaai2026.jsonl'), lambda x: x.get('volume') == '40' and long_enough(x))
add_cr('KDD', 2025, load('cr/kdd2025v1.jsonl') + load('cr/kdd2025v2.jsonl'), long_enough)
add_cr('KDD', 2026, load('cr/kdd2026v1.jsonl') + load('cr/kdd2026v2.jsonl'), long_enough)
for y in (2025, 2026):
    add_cr('CHI', y, load(f'cr/chi{y}.jsonl'))
    add_cr('ICRA', y, load(f'cr/icra{y}.jsonl'))
    add_cr('ICASSP', y, load(f'cr/icassp{y}.jsonl'), lambda x, y=y: (x.get('container-title') or [''])[0].startswith(f'ICASSP {y} - '))
    add_cr('SDM', y, load(f'cr/sdm{y}.jsonl'))
    add_cr('ISMB', y, load(f'cr/ismb{y}.jsonl'), lambda x: x.get('issue') == 'Supplement_1')
    add_cr('DASFAA', y, sum((load(f) for f in sorted(glob.glob(os.path.join(CR, f'dasfaa{y}_*.jsonl')))), []))
add_cr('BIBM', 2025, load('cr/bibm2025.jsonl'))
add_cr('BIBM', 2026, load('cr/bibm2026.jsonl'))
add_cr('ECCV', 2026, load('cr/eccv2026.jsonl'))

if __name__ == '__main__':
    json.dump(out, open(os.path.join(ROOT, '.cache', 'all_papers.json'), 'w'), ensure_ascii=False)
    from collections import Counter
    for k, v in sorted(Counter((p['conf'], p['year']) for p in out).items()):
        print(k, v)
