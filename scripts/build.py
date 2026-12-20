"""Build the catalog from cached proceedings, or use --render / --check offline."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

from catalog import CONFS, LABELS, NO_EDITION, NOT_AVAILABLE, YEARS
from categorize import NAMES, ORDER, categorize
from medfilter import is_medical
from render import pages

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / 'data/papers.csv'
FIELDS = ['year', 'conference', 'category', 'track', 'title', 'url']


def read_list(name):
    lines = (ROOT / 'data' / name).read_text(encoding='utf-8').splitlines()
    return {line.strip() for line in lines if line.strip() and not line.startswith('#')}


def validate(rows):
    if set(LABELS) != set(NAMES):
        raise ValueError('Update TOPICS in scripts/catalog.py for all categories')
    urls, titles, editions = set(), set(), set()
    for i, r in enumerate(rows, 2):
        if set(r) != set(FIELDS) or any(v is None or '\n' in str(v) or '\r' in str(v) for v in r.values()):
            raise ValueError(f'Row {i}: invalid columns or multiline field')
        c, y = r['conference'], int(r['year'])
        if c not in CONFS or y not in YEARS or (c, y) in NO_EDITION or r['category'] not in NAMES:
            raise ValueError(f'Row {i}: invalid conference, year or category')
        r['year'] = y
        editions.add((c, y))
        url = r['url']
        parsed = urlsplit(url)
        if (parsed.scheme != 'https' or not parsed.hostname or not parsed.path
                or any(ch.isspace() or ch in '<>\\()' for ch in url) or url in urls):
            raise ValueError(f'Row {i}: invalid or duplicate URL {url}')
        urls.add(url)
        key = (c, y, r['title'].strip().casefold())
        if not key[-1] or key in titles:
            raise ValueError(f'Row {i}: missing or duplicate title {key}')
        titles.add(key)
    missing = {(c, y) for c in CONFS for y in YEARS} - editions - NO_EDITION.keys() - NOT_AVAILABLE.keys()
    if missing:
        raise ValueError(f'Incomplete data, missing editions: {sorted(missing)}')


def load_rows():
    with CSV.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f'Expected CSV columns: {FIELDS}')
        rows = list(reader)
    validate(rows)
    return rows


def select(allow_removals=False):
    papers = json.loads((ROOT / '.cache/all_papers.json').read_text(encoding='utf-8'))
    exclude = read_list('exclude_titles.txt')
    include = read_list('include_titles.txt')
    if include & exclude:
        raise ValueError('Titles cannot be both included and excluded')
    old = {(r['conference'], r['year'], r['title']): r['category']
           for r in (load_rows() if CSV.exists() else [])}
    rows, seen = [], set()
    for p in papers:
        c, y, t = p['conf'], int(p['year']), p['title']
        keep = (c == 'MICCAI' or (c == 'IJCAI' and p['track'] == 'AI and Health')
                or t in include or is_medical(t))
        key = (c, y, t)
        if not keep or t in exclude or key in seen:
            continue
        seen.add(key)
        rows.append(dict(year=y, conference=c, category=old.get(key) or categorize(t),
                         track=p['track'], title=t, url=p['url']))
    validate(rows)
    removed = Counter((c, y) for c, y, t in old.keys() - seen if t not in exclude)
    if removed and not allow_removals:
        raise ValueError(f'Unexpected removals: {dict(removed)}. Check caches before using --allow-removals.')
    rows.sort(key=lambda r: (-r['year'], list(CONFS).index(r['conference']),
                             ORDER.index(r['category']), r['title'].casefold()))
    return rows


def write_csv(rows):
    tmp = CSV.with_suffix('.csv.tmp')
    with tmp.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(CSV)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--render', action='store_true', help='rebuild pages from CSV')
    mode.add_argument('--check', action='store_true', help='validate CSV and compare generated files')
    mode.add_argument('--allow-removals', action='store_true', help='accept removals during a full rebuild')
    args = parser.parse_args()
    if args.render or args.check:
        rows = load_rows()
    else:
        rows = select(args.allow_removals)
        write_csv(rows)
    stale = []
    for name, content in pages(rows).items():
        path = ROOT / name
        if path.exists() and path.read_text(encoding='utf-8') == content:
            continue
        if args.check:
            stale.append(name)
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(content, encoding='utf-8')
    if stale:
        raise SystemExit(f'Run python3 scripts/build.py --render. Stale files: {stale}')
    print('Checked' if args.check else 'Rendered', len(rows), 'papers')


if __name__ == '__main__':
    main()
