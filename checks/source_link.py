import hashlib, re, sys
from html.parser import HTMLParser

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.footer = False
        self.links = []
        self.source = []
        self.anchor = None

    def handle_starttag(self, tag, attrs):
        if tag == 'footer':
            self.footer = True
        if tag == 'a':
            self.anchor = dict(attrs).get('href')
            self.links.append(self.anchor)
            self.label = ''

    def handle_data(self, data):
        if self.anchor:
            self.label += data

    def handle_endtag(self, tag):
        if tag == 'a' and self.anchor:
            if self.footer and self.label.strip() == 'Source':
                self.source.append(self.anchor)
            self.anchor = None
        if tag == 'footer':
            self.footer = False

digest, size, old, new = sys.argv[1:]
data = open('index.html', 'rb').read()
if not re.fullmatch(r"https://github\.com/[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", old) or old == new:
    sys.exit(3)
anchors = re.findall(r'<a\s+href="' + re.escape(new) +
                     r'"(?:\s+(?:title|target)="[\w -]+")*\s*>\s*Source\s*</a>', data.decode())
if len(anchors) != 1 or old.encode() in data:
    sys.exit(4)
links = Links()
links.feed(data.decode())
links.close()
if len(links.links) != 8 or not all(links.links) or links.source != [new] or data.count(new.encode()) != 1:
    sys.exit(1)
if hashlib.sha256(data.replace(new.encode(), old.encode())).hexdigest() != digest:
    sys.exit(2)
print(hashlib.sha256(data).hexdigest())
