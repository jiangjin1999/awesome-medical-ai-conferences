"""Render all views from the same validated paper list."""
import json
from collections import Counter, defaultdict
from pathlib import Path

from catalog import CONFS, CROSSREF_NOTE, LABELS, NO_EDITION, NOT_AVAILABLE, SOURCES, TOPICS, YEARS
from categorize import NAMES

HERE = Path(__file__).resolve().parent
VENUES = sorted(CONFS, key=str.casefold)


def template(name, **values):
    text = (HERE / name).read_text(encoding='utf-8')
    for key, value in values.items():
        text = text.replace('{{' + key + '}}', str(value))
    return text


def md_escape(text):
    for char in r'\$`[]|*_':
        text = text.replace(char, '\\' + char)
    return text.replace('<', '&lt;').replace('>', '&gt;')


def topic_menu(counts, prefix):
    lines = ['| 方向 | 主题与篇数 |', '| :--- | :--- |']
    for group, labels in TOPICS.items():
        links = [f'[{name} {counts[k]:,}]({prefix}#{k})' for k, name in labels.items() if counts[k]]
        if links:
            lines.append(f'| {group} | {" · ".join(links)} |')
    return '\n'.join(lines)


def notes(counts, years):
    pending = [note for (c, y), note in NOT_AVAILABLE.items() if y in years and not counts[c, y]]
    absent = [note for (c, y), note in NO_EDITION.items() if y in years]
    return '> ' + ''.join(pending + absent) if pending or absent else ''


def home(rows, counts, topics):
    years = ' | '.join(f'[{y}]({y}/README.md)' for y in YEARS)
    table = [f'| 会议 | {years} | 高频主题 |', '| :--- | ' + '---: | ' * len(YEARS) + ':--- |']
    for c in VENUES:
        cells = []
        for y in YEARS:
            n = counts[c, y]
            empty = '待补' if (c, y) in NOT_AVAILABLE else '—'
            cells.append(f'[{n:,}]({y}/{c}.md)' if n else empty)
        common = sum((topics[c, y] for y in YEARS), Counter())
        links = ' · '.join(f'[{LABELS[k]}](TOPICS.md#{k})' for k, _ in common.most_common(2))
        table.append(f'| **[{c}](docs/DEADLINES.md#{c.lower()})** | {" | ".join(cells)} | {links} |')
    totals = ' | '.join(f'**{sum(counts[c, y] for c in VENUES):,}**' for y in YEARS)
    table.append(f'| **合计** | {totals} | |')
    all_topics = Counter(r['category'] for r in rows)
    return template('README.template.md', TOTAL=f'{len(rows):,}', VENUES=len(VENUES),
                    CATEGORIES=len(all_topics), YEARS=years.replace(' | ', ' · '),
                    CONFERENCES='\n'.join(table), NOTES=notes(counts, YEARS),
                    TOPICS=topic_menu(all_topics, 'TOPICS.md'))


def annual(year, counts, topics):
    other = [f'[{y}](../{y}/README.md)' for y in YEARS if y != year]
    nav = ' · '.join(other + ['[全部主题](../TOPICS.md)', '[投稿日历](../docs/DEADLINES.md)'])
    venues = [c for c in VENUES if counts[c, year]]
    total = sum(counts[c, year] for c in venues)
    lines = [f'[首页](../README.md) / {year}　·　{nav}', '', f'# {year} 年医学 AI 论文', '',
             f'**{total:,} 篇** · {len(venues)} 个会议。点击主题直达该会议的论文列表。', '',
             '| 会议 | 篇数 | 级别 | 收录最多的主题 |', '| :--- | ---: | :---: | :--- |']
    for c in venues:
        links = ' · '.join(f'[{LABELS[k]} {n}]({c}.md#{k})' for k, n in topics[c, year].most_common(3))
        lines.append(f'| [{c}]({c}.md) | {counts[c, year]:,} | {CONFS[c]["level"]} | {links} |')
    lines += ['', notes(counts, [year]), '', '## 全部主题', '']
    for c in venues:
        links = ' · '.join(f'[{LABELS[k]} {n}]({c}.md#{k})' for k, n in topics[c, year].most_common())
        lines += [f'<details><summary>{c} · {len(topics[c, year])} 个主题</summary>', '', links, '', '</details>', '']
    return '\n'.join(lines)


def topic_index(topics):
    totals = sum(topics.values(), Counter())
    lines = ['[首页](README.md) / 主题索引', '', '# 按主题查论文', '',
             '按研究方向选择主题，再点击会议名直达论文列表。每篇论文只计入一个主题。', '',
             topic_menu(totals, ''), '']
    for k in LABELS:
        if not totals[k]:
            continue
        en, zh = NAMES[k]
        lines += [f'<a id="{k}"></a>', '', f'## {zh} · {totals[k]:,} 篇', '', en, '',
                  '| 年份 | 篇数 | 会议与篇数 |', '| :--- | ---: | :--- |']
        for y in YEARS:
            by_conf = Counter({c: topics[c, y][k] for c in VENUES if topics[c, y][k]})
            links = ' · '.join(f'[{c} {n}]({y}/{c}.md#{k})' for c, n in by_conf.most_common())
            lines.append(f'| [{y}]({y}/README.md) | {sum(by_conf.values()):,} | {links or "—"} |')
        lines += ['', '[↑ 返回主题索引](#按主题查论文)', '']
    return '\n'.join(lines)


def conference(c, y, papers, counts):
    meta = CONFS[c]
    by = defaultdict(list)
    for r in papers:
        by[r['category']].append(r)
    src, url = SOURCES.get((c, y), CROSSREF_NOTE)
    nav = [f'[首页](../README.md) / [{y}](README.md) / {c}']
    nav.extend(f'[{c} {year}](../{year}/{c}.md)' for year in YEARS if year != y and counts[c, year])
    nav.append('[跨会议查找](../TOPICS.md)')
    lines = ['　·　'.join(nav), '', f'# {c} {y}', '', meta['name'], '',
             f'**{len(papers):,} 篇** · {len(by)} 个主题 · [{src}]({url}) · '
             f'[投稿方向](../docs/DEADLINES.md#{c.lower()})', '',
             f'> {meta["scope"]}', '', '## 目录', '',
             topic_menu(Counter(r['category'] for r in papers), ''), '']
    for k in LABELS:
        if not by[k]:
            continue
        en, zh = NAMES[k]
        lines += [f'<a id="{k}"></a>', '', f'## {zh} · {len(by[k])} 篇', '', en, '']
        for r in sorted(by[k], key=lambda r: r['title'].casefold()):
            tag = '' if r['track'] in ('', 'Main', 'Main Track') else f' `{r["track"]}`'
            lines.append(f'- [{md_escape(r["title"])}]({r["url"]}){tag}')
        lines += ['', f'[↑ 返回目录](#目录) · [其他会议的同主题论文](../TOPICS.md#{k})', '']
    return '\n'.join(lines)


def safe_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')


def search_page(rows):
    # One record per line keeps changes to the standalone HTML diffable.
    records = ',\n'.join(safe_json([r['year'], r['conference'], r['category'], r['track'],
                                    r['title'], r['url']]) for r in rows)
    return template('search.template.html', LABELS=safe_json(LABELS), RECORDS=records)


def pages(rows):
    groups = defaultdict(list)
    topics = defaultdict(Counter)
    for r in rows:
        key = (r['conference'], r['year'])
        groups[key].append(r)
        topics[key][r['category']] += 1
    counts = Counter({key: len(group) for key, group in groups.items()})
    result = {'README.md': home(rows, counts, topics), 'TOPICS.md': topic_index(topics),
              'docs/index.html': search_page(rows)}
    for y in YEARS:
        result[f'{y}/README.md'] = annual(y, counts, topics)
    for (c, y), papers in groups.items():
        result[f'{y}/{c}.md'] = conference(c, y, papers, counts)
    return result
