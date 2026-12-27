from html.parser import HTMLParser
import hashlib, re, sys

digest, size, pdf = sys.argv[1:]
class Navigation(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_nav = False
        self.labels = []
        self.count = 0
        self.active = False

    def handle_starttag(self, tag, attrs):
        if tag == "nav":
            self.in_nav = True
        if tag == "a":
            self.count += 1
            self.active = self.in_nav and dict(attrs).get("href") == pdf
            self.text = ""

    def handle_data(self, data):
        if self.active:
            self.text += data

    def handle_endtag(self, tag):
        if tag == "a" and self.active:
            self.labels.append(self.text.strip())
            self.active = False
        if tag == "nav":
            self.in_nav = False

data = open("index.html", "rb").read()
original = data.replace(b"Resume (PDF)", b"Resume")
anchors = re.findall(rb'<a\s+href="([A-Za-z0-9][A-Za-z0-9 _.-]*\.pdf)"\s+target="[_a-zA-Z0-9]+"'
                     rb'\s+title="Resume"\s*>\s*Resume\s*</a>', original)
if anchors != [pdf.encode()]:
    sys.exit(3)
page = Navigation()
page.feed(data.decode())
page.close()
if page.count != 8 or page.labels != ["Resume (PDF)"] or data.count(b"Resume (PDF)") != 1:
    sys.exit(1)
if hashlib.sha256(data.replace(b"Resume (PDF)", b"Resume")).hexdigest() != digest:
    sys.exit(2)
print(hashlib.sha256(data).hexdigest())
