"""Offline regression checks for data integrity and navigation."""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build
from render import safe_json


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
