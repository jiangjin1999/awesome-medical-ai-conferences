"""Download proceedings metadata from the Crossref REST API into .cache/crossref/.

Used for venues whose publisher pages are not openly scrapable
(AAAI, KDD, CHI, ICRA, ICASSP, BIBM, SDM, ECCV 2026, ISMB, DASFAA).
Usage: python3 scripts/fetch_crossref.py
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, '.cache', 'crossref')
UA = 'awesome-medical-ai-conferences/1.0'

# name -> Crossref filter.  Container titles containing commas cannot be used in
# a filter, so ICASSP is fetched by its publication date and filtered later.
TARGETS = {
    'aaai2025': 'issn:2374-3468,from-pub-date:2025-01-01,until-pub-date:2025-12-31',
    'aaai2026': 'issn:2374-3468,from-pub-date:2026-01-01,until-pub-date:2026-12-31',
    'kdd2025v1': 'container-title:Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1',
    'kdd2025v2': 'container-title:Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2',
    'kdd2026v1': 'container-title:Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1',
    'kdd2026v2': 'container-title:Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2',
    'chi2025': 'container-title:Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems',
    'chi2026': 'container-title:Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems',
    'icra2025': 'container-title:2025 IEEE International Conference on Robotics and Automation (ICRA)',
    'icra2026': 'container-title:2026 IEEE International Conference on Robotics and Automation (ICRA)',
    'icassp2025': 'prefix:10.1109,from-pub-date:2025-04-06,until-pub-date:2025-04-06',
    'icassp2026': 'prefix:10.1109,from-pub-date:2026-05-03,until-pub-date:2026-05-05',
    'bibm2025': 'container-title:2025 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)',
    'bibm2026': 'container-title:2026 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)',
    'sdm2025': 'container-title:Proceedings of the 2025 SIAM International Conference on Data Mining (SDM)',
    'sdm2026': 'container-title:Proceedings of the 2026 SIAM International Conference on Data Mining (SDM)',
    'eccv2026': 'container-title:Computer Vision – ECCV 2026',
    # ISMB proceedings = Bioinformatics, Supplement_1 issue of the year
    'ismb2025': 'issn:1367-4811,from-pub-date:2025-06-01,until-pub-date:2025-07-31',
    'ismb2026': 'issn:1367-4811,from-pub-date:2026-06-01,until-pub-date:2026-07-31',
}
# DASFAA (Springer LNCS): one ISBN per proceedings part
DASFAA = {
    2025: ['9789819538263', '9789819538294', '9789819539055', '9789819541485', '9789819541546', '9789819541577'],
    2026: ['9789819203628', '9789819203659', '9789819203680', '9789819203710', '9789819203741', '9789819203772'],
}
for y, isbns in DASFAA.items():
    for isbn in isbns:
        TARGETS[f'dasfaa{y}_{isbn}'] = f'isbn:{isbn}'


def query(params, tries=5):
    url = 'https://api.crossref.org/works?' + urllib.parse.urlencode(params)
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            return json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e:  # rate limits, timeouts
            print('  retry:', e, file=sys.stderr)
            time.sleep(5 * (t + 1))
    raise RuntimeError(url)


def fetch(flt, out):
    cursor, items = '*', []
    while True:
        m = query({'filter': flt, 'rows': 1000, 'cursor': cursor,
                   'select': 'DOI,title,author,page,container-title,volume,issue,published,ISBN,type,URL'})['message']
        if not m['items']:
            break
        items += m['items']
        cursor = m['next-cursor']
        if len(items) >= m['total-results']:
            break
        time.sleep(1)
    if not items and os.path.isfile(out) and os.path.getsize(out):
        raise RuntimeError(f'Empty response, kept existing {out}')
    with open(out + '.tmp', 'w', encoding='utf-8') as f:
        for it in items:
            f.write(json.dumps(it) + '\n')
    os.replace(out + '.tmp', out)
    return len(items)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, flt in TARGETS.items():
        out = os.path.join(OUT, name + '.jsonl')
        if os.path.exists(out) and os.path.getsize(out) > 0 and '--force' not in sys.argv:
            continue
        print(name, fetch(flt, out), flush=True)
        time.sleep(2)
