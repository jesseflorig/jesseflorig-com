import unittest
from checks.support import accepts


class ResumeLabel(unittest.TestCase):
    pdf = "Example Resume.pdf"
    anchor = b'<a href="Example Resume.pdf"\n target="_new" title="Resume">\n  Resume\n</a>'
    page = b'<nav>' + anchor + b'</nav>' + b'<a href="/">Other</a>'*7

    def check(self, page, candidate=None):
        if candidate is None:
            candidate = page.replace(b'  Resume\n', b'  Resume (PDF)\n')
        return accepts("resume_label", page, candidate, self.pdf)

    def test_exact_label_only(self):
        self.assertTrue(self.check(self.page))
        edit = self.page.replace(b'  Resume\n', b'  Resume (PDF)\n')
        for bad in [self.page, edit.replace(b'_new', b'_blank'),
                    edit.replace(b'title="Resume"', b'title="Resume (PDF)"'),
                    edit.replace(b'.pdf', b'.html'), edit.replace(b'Other', b'Changed')]:
            self.assertFalse(self.check(self.page, bad))

    def test_reject_ambiguous_or_remote_destination(self):
        for page in [self.page*2, self.page.replace(b'Example', b'https://example'),
                     self.page.replace(b'Example', b'Other'), self.page.replace(b'nav', b'footer')]:
            self.assertFalse(self.check(page))
