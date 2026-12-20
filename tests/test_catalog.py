"""Offline regression checks for data integrity and navigation."""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build
from render import SITE, safe_json


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = build.load_rows()

    def test_reject_invalid_rows(self):
        for key, value in [('category', 'typo'), ('url', 'javascript:alert(1)'),
                           ('title', ' '), ('year', 1900)]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                build.validate([{**self.rows[0], key: value}] + self.rows[1:])
        with self.assertRaisesRegex(ValueError, 'duplicate URL'):
            build.validate(self.rows + [self.rows[0]])

    def test_no_accidental_removals(self):
        papers = [dict(conf=r['conference'], **r) for r in self.rows[1:]]
        with patch.object(build.json, 'loads', return_value=papers), \
             patch.object(Path, 'read_text', return_value=''), \
             patch.object(build, 'is_medical', return_value=True), \
             self.assertRaisesRegex(ValueError, 'Unexpected removals'):
            build.select()

    def test_paper_destinations(self):
        expected = Counter((r['year'], r['conference'], r['category'], r['url']) for r in self.rows)
        actual = Counter()
        for year in build.YEARS:
            for file in (ROOT / str(year)).glob('*.md'):
                category = None
                for line in file.read_text(encoding='utf-8').splitlines():
                    anchor = re.match(r'<a id="([^"]+)">', line)
                    if anchor:
                        category = anchor[1]
                    paper = re.match(r'^- \[.*\]\((https://[^)]+)\)', line)
                    if paper:
                        actual[year, file.stem, category, paper[1]] += 1
        self.assertEqual(expected, actual)

    def test_search_data(self):
        html = (ROOT / 'docs/index.html').read_text(encoding='utf-8')
        records = json.loads(html.split('id="papers">')[1].split('</script>')[0])
        self.assertEqual(records, [[r[field] for field in build.FIELDS] for r in self.rows])
        self.assertNotIn('<', safe_json('</script>'))

    def test_directory_filters(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        expected = Counter((r['year'], r['conference'], r['category']) for r in self.rows)
        links = re.findall(r'\]\((https://[^)]+)\) \| ([\d,]+) \|', readme)
        found = {}
        for url, count in links:
            if not url.startswith(SITE):
                continue
            query = parse_qs(urlsplit(url).query)
            key = int(query['year'][0]), query['venue'][0], query['topic'][0]
            self.assertNotIn(key, found)
            found[key] = int(count.replace(',', ''))
        self.assertEqual(dict(expected), found)
        self.assertLess(len(readme.encode()), 500 * 1024)

    def test_notes_follow_paper_urls(self):
        html = (ROOT / 'docs/index.html').read_text(encoding='utf-8')
        notes = json.loads(html.split('id="notes">')[1].split('</script>')[0])
        source = (ROOT / 'data/notes.jsonl').read_text(encoding='utf-8')
        by_url = {n['url']: n for n in map(json.loads, source.splitlines())}
        self.assertEqual(len(notes), len(self.rows))
        for row, note in zip(self.rows, notes):
            record = by_url.get(row['url'])
            expected = [record[k] for k in ('summary', 'basis', 'datasets', 'data')] if record else None
            self.assertEqual(note, expected)

    def test_continuous_browsing(self):
        files = ['README.md', 'docs/index.html', *(f'{y}/README.md' for y in build.YEARS)]
        for name in files:
            page = (ROOT / name).read_text(encoding='utf-8')
            self.assertNotRegex(page, r"""<details\b|element\(['"]details['"]|全部展开|全部收起""", name)

    def test_local_links(self):
        files = [file for folder in [ROOT, ROOT / 'docs', *(ROOT / str(y) for y in build.YEARS)]
                 for file in folder.glob('*.md')]
        pages = {file: file.read_text(encoding='utf-8') for file in files}
        anchors = {}
        for file, text in pages.items():
            ids = set(re.findall(r'<a id="([^"]+)">', text))
            ids.update(h.lower().replace(' ', '-') for h in re.findall(r'^#+ (.+)$', text, re.M))
            anchors[file] = ids
        for file, text in pages.items():
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if link.startswith('https://'):
                    continue
                relative, _, anchor = link.partition('#')
                target = (file.parent / relative).resolve() if relative else file
                self.assertTrue(target.is_file(), f'{file}: {link}')
                if anchor:
                    self.assertIn(anchor, anchors[target], f'{file}: {link}')


if __name__ == '__main__':
    unittest.main()
