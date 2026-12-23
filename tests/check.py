from html.parser import HTMLParser
from pathlib import Path
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.links=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if 'href' in a: self.links.append(a['href'])
page=Page()
root=Path(__file__).resolve().parents[1]
page.feed((root/'index.html').read_text())
for link in page.links:
    if link.startswith('#'): assert link[1:] in page.ids, link
    else: assert (root/link).exists(), link
assert {'home','about','features','gallery-title'} <= page.ids
print('Local anchors and resources passed.')
