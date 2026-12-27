import unittest
from checks.support import accepts


class SourceLink(unittest.TestCase):
    old = 'https://github.com/example/old'
    new = 'https://github.com/example/site'
    anchor = f'<a href="{old}" target="_new" title="Source">Source</a>'
    page = ('<a href="/other">Other</a>'*7 + '<footer>' + anchor + '</footer>\n').encode()

    def check(self, page, candidate=None):
        if candidate is None:
            candidate = page.replace(self.old.encode(), self.new.encode())
        return accepts("source_link", page, candidate, self.old, self.new)

    def test_only_url_changed(self):
        self.assertTrue(self.check(self.page))
        edit = self.page.replace(self.old.encode(), self.new.encode())
        for bad in (self.page, edit + b' ', edit.replace(b'_new', b'_blank'), edit.replace(b'/other', b'/new')):
            self.assertFalse(self.check(self.page, bad))

    def test_refuse_unexpected_source(self):
        for page in (self.page*2, self.page.replace(b'Source', b'Profile'),
                     self.page.replace(b'title=', b'onclick='), self.page.replace(b'footer', b'nav'),
                     self.page.replace(b'<a href="/other">Other</a>', b'', 1)):
            self.assertFalse(self.check(page))
