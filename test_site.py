from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).parent

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.ids = set()
        self.links = []
        self.counts = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.counts[tag] = self.counts.get(tag, 0) + 1
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('href', '').startswith('#'):
            self.links.append(attrs['href'][1:])
    def handle_data(self, data):
        self.text.append(data)

class HomepageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = Page()
        cls.page.feed((ROOT / 'index.html').read_text(encoding='utf-8-sig'))

    def test_structure(self):
        self.assertEqual(self.page.counts['section'], 5)
        self.assertEqual(self.page.counts['article'], 18)
        self.assertEqual(self.page.counts['li'], 40)
        self.assertEqual(self.page.counts['h1'], 1)
        self.assertTrue(set(self.page.links) <= self.page.ids)

    def test_persian_copy(self):
        prompt = (ROOT / 'prompt.txt').read_text(encoding='utf-8-sig')
        parts = re.split(r'^OPTIQ WEBSITE — SECTION 0[2-5]\s*$', prompt, flags=re.M)
        blocks = [parts[0].split('4. HERO SECTION CONTENT')[1].split('Do not rewrite')[0]]
        for part in parts[1:]:
            blocks.append(part.split('4. EXACT CONTENT')[1].split('\n5. ')[0])
        text = ''.join(self.page.text)
        for block in blocks:
            for line in block.splitlines():
                line = line.strip().removeprefix('• ').strip()
                if re.search(r'[\u0600-\u06ff]', line) and not line.startswith('Alireza Amini,'):
                    with self.subTest(line=line):
                        self.assertIn(line, text)

if __name__ == '__main__':
    unittest.main()
