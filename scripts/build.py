"""Select medical papers and render the markdown pages.

  python3 scripts/build.py            # select from .cache/all_papers.json -> data/papers.csv, then render
  python3 scripts/build.py --render   # only render markdown from data/papers.csv (after manual edits)

Selection: MICCAI and the IJCAI "AI and Health" track are kept whole; every other
venue is filtered by title (scripts/medfilter.py).  data/exclude_titles.txt and
data/include_titles.txt hold manual corrections.  Categories come from
scripts/categorize.py; a "category" value already present in data/papers.csv wins.
"""
import csv
import json
import os
import sys
from collections import Counter, OrderedDict, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from categorize import NAMES, ORDER, categorize  # noqa: E402
from medfilter import is_medical  # noqa: E402

YEARS = [2026, 2025]

# Order inside a year = the deadline-month order of the conference table in README.
CONFS = OrderedDict([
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
    ('BIBM', 2026): 'BIBM 2026（2026 年 12 月召开）的论文集尚未在 IEEE / Crossref 上线，上线后重新运行脚本即可补全。',
}
# Conference-years that do not exist.
NO_EDITION = {
    ('ICCV', 2026): 'ICCV 为双年会（奇数年），2026 年无 ICCV。',
    ('ECCV', 2025): 'ECCV 为双年会（偶数年），2025 年无 ECCV。',
    ('NAACL', 2026): '2026 年没有 NAACL（下一届为 NAACL 2027）。',
}

TRACK_TAGS = {'Main': '', 'Main Track': '', '': ''}


def read_list(path):
    p = os.path.join(ROOT, path)
    if not os.path.exists(p):
        return set()
    return {l.strip() for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')}


def select():
    papers = json.load(open(os.path.join(ROOT, '.cache', 'all_papers.json'), encoding='utf-8'))
    exclude = read_list('data/exclude_titles.txt')
    include = read_list('data/include_titles.txt')
    old = {}
    csv_path = os.path.join(ROOT, 'data', 'papers.csv')
    if os.path.exists(csv_path):  # keep manual category edits
        for r in csv.DictReader(open(csv_path, encoding='utf-8')):
            old[(r['conference'], r['year'], r['title'])] = r['category']
    rows, seen = [], set()
    for p in papers:
        t = p['title']
        keep = (p['conf'] == 'MICCAI' or (p['conf'] == 'IJCAI' and p['track'] == 'AI and Health')
                or t in include or is_medical(t))
        if not keep or t in exclude:
            continue
        key = (p['conf'], str(p['year']), t)
        if key in seen:
            continue
        seen.add(key)
        cat = old.get(key) or categorize(t)
        rows.append(dict(year=p['year'], conference=p['conf'], category=cat, track=p['track'], title=t, url=p['url']))
    rows.sort(key=lambda r: (-int(r['year']), list(CONFS).index(r['conference']), ORDER.index(r['category']), r['title'].lower()))
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['year', 'conference', 'category', 'track', 'title', 'url'])
        w.writeheader()
        w.writerows(rows)
    print('selected', len(rows), 'papers')


def load_rows():
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'papers.csv'), encoding='utf-8')))
    for r in rows:
        r['year'] = int(r['year'])
    return rows


def md_escape(t):
    t = t.replace('\\', '\\\\').replace('$', '\\$').replace('`', '\\`')
    return t.replace('[', '\\[').replace(']', '\\]').replace('|', '\\|').replace('*', '\\*').replace('_', '\\_').replace('<', '&lt;').replace('>', '&gt;')


def cat_label(k):
    en, zh = NAMES[k]
    return f'{en}｜{zh}'


def source_of(conf, year):
    return SOURCES.get((conf, year), CROSSREF_NOTE)


def render_conf(conf, year, rows, outdir):
    meta = CONFS[conf]
    by = defaultdict(list)
    for r in rows:
        by[r['category']].append(r)
    cats = [k for k in ORDER if by.get(k)]
    src_name, src_url = source_of(conf, year)
    L = [f'# {conf} {year} · 医学 AI 论文', '',
         f'> **{meta["name"]}** · 级别 {meta["level"]} · 相关 Track：{meta["track"]}  ',
         f'> 收录 **{len(rows)}** 篇 · 范围：{meta["scope"]} · 来源：[{src_name}]({src_url})', '',
         f'[← {year} 年目录](README.md) · [← 首页](../README.md)', '',
         '## 目录', '']
    for k in cats:
        L.append(f'- [{cat_label(k)}](#{k}) ({len(by[k])})')
    L.append('')
    for k in cats:
        L += [f'<a id="{k}"></a>', '', f'## {cat_label(k)}', '']
        for r in sorted(by[k], key=lambda r: r['title'].lower()):
            tag = TRACK_TAGS.get(r['track'], f' `{r["track"]}`')
            L.append(f'- [{md_escape(r["title"])}]({r["url"]}){tag}')
        L += ['', '[↑ 回到目录](#目录)', '']
    open(os.path.join(outdir, f'{conf}.md'), 'w', encoding='utf-8').write('\n'.join(L))
    return cats, by


def render():
    rows = load_rows()
    groups = defaultdict(list)
    for r in rows:
        groups[(r['conference'], r['year'])].append(r)
    toc = {}
    for y in YEARS:
        outdir = os.path.join(ROOT, str(y))
        os.makedirs(outdir, exist_ok=True)
        YL = [f'# {y} 年医学 AI 论文', '',
              f'[← 首页](../README.md)', '',
              '会议按截稿月份排序（与首页会议表一致），会议内按主题分类。', '']
        total = sum(len(groups[(c, y)]) for c in CONFS)
        YL += [f'本年共收录 **{total}** 篇。', '', '| 会议 | 篇数 | 级别 | 相关 Track |', '| --- | ---: | :---: | --- |']
        for c in CONFS:
            n = len(groups[(c, y)])
            if n:
                YL.append(f'| [{c} {y}]({c}.md) | {n} | {CONFS[c]["level"]} | {CONFS[c]["track"]} |')
            elif (c, y) in NOT_AVAILABLE:
                YL.append(f'| {c} {y} | 待上线 | {CONFS[c]["level"]} | {CONFS[c]["track"]} |')
        YL.append('')
        notes = [v for (c, yy), v in list(NOT_AVAILABLE.items()) + list(NO_EDITION.items()) if yy == y]
        if notes:
            YL += ['> ' + '  \n> '.join(notes), '']
        toc[y] = []
        for c in CONFS:
            rs = groups[(c, y)]
            if not rs:
                continue
            cats, by = render_conf(c, y, rs, outdir)
            toc[y].append((c, len(rs), [(k, len(by[k])) for k in cats]))
            YL += [f'## [{c} {y}]({c}.md) · {len(rs)} 篇', '']
            YL += [f'- [{cat_label(k)}]({c}.md#{k}) ({len(by[k])})' for k in cats]
            YL.append('')
        open(os.path.join(outdir, 'README.md'), 'w', encoding='utf-8').write('\n'.join(YL))
    render_readme(rows, groups, toc)
    print('rendered', len(rows), 'papers')


def render_readme(rows, groups, toc):
    tpl = open(os.path.join(HERE, 'README.template.md'), encoding='utf-8').read()
    # nested table of contents: year -> conference -> categories
    T = []
    for y in YEARS:
        n = sum(c[1] for c in toc[y])
        T += [f'### [{y}]({y}/README.md) · {n} 篇', '']
        for c, cnt, cats in toc[y]:
            T.append(f'- **[{c} {y}]({y}/{c}.md)** ({cnt})')
            T.append('  <br>' + ' · '.join(f'[{NAMES[k][1]}]({y}/{c}.md#{k}) {m}' for k, m in cats))
        for (c, yy), v in NOT_AVAILABLE.items():
            if yy == y:
                T.append(f'- **{c} {y}**：待上线')
        T.append('')
    # statistics table
    S = ['| 会议 | ' + ' | '.join(str(y) for y in YEARS) + ' |', '| --- | ' + ' | '.join('---:' for _ in YEARS) + ' |']
    for c in CONFS:
        cells = []
        for y in YEARS:
            n = len(groups[(c, y)])
            cells.append(f'[{n}]({y}/{c}.md)' if n else ('待上线' if (c, y) in NOT_AVAILABLE else '—'))
        S.append(f'| {c} | ' + ' | '.join(cells) + ' |')
    S.append('| **合计** | ' + ' | '.join(f'**{sum(len(groups[(c, y)]) for c in CONFS)}**' for y in YEARS) + ' |')
    # category statistics
    cc = Counter(r['category'] for r in rows)
    C = ['| 分类 | 篇数 |', '| --- | ---: |'] + [f'| {cat_label(k)} | {cc[k]} |' for k in ORDER if cc[k]]
    out = (tpl.replace('{{TOTAL}}', str(len(rows)))
              .replace('{{TOC}}', '\n'.join(T))
              .replace('{{STATS}}', '\n'.join(S))
              .replace('{{CATSTATS}}', '\n'.join(C)))
    open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8').write(out)


if __name__ == '__main__':
    if '--render' not in sys.argv:
        select()
    render()
