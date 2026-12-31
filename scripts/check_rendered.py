"""Validate the actual GitHub Pages/Jekyll output, not just the Markdown source."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()
EXPECTED = 17
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
SKIP = {"pre","code","script","style","textarea"}
RAW_MARKDOWN = re.compile(r"\[!\[|\]\(https?://|\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]|\*\*[^*\n]+\*\*|(?:^|\n)\s*#{2,6}\s+\w|(?:^|\n)\s*(?:```|~~~)|\{#[\w-]+\}|\{%\s*(?:end)?raw\s*%\}", re.M)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack=[]; self.ids=set(); self.duplicates=set(); self.links=[]
        self.raw=[]; self.details=0; self.summaries=0; self.tables=0; self.pre=0; self.h1=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids: self.duplicates.add(attrs['id'])
            self.ids.add(attrs['id'])
        if tag in ('a','link') and attrs.get('href'): self.links.append(attrs['href'])
        if tag in ('img','script') and attrs.get('src'): self.links.append(attrs['src'])
        if tag == 'details': self.details += 1
        if tag == 'summary': self.summaries += 1
        if tag == 'table': self.tables += 1
        if tag == 'pre': self.pre += 1
        if tag == 'h1': self.h1 += 1
        if tag not in VOID: self.stack.append(tag)
    def handle_startendtag(self,tag,attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID: self.handle_endtag(tag)
    def handle_endtag(self,tag):
        if tag in self.stack:
            self.stack=self.stack[:len(self.stack)-1-self.stack[::-1].index(tag)]
    def handle_data(self,data):
        if not SKIP.intersection(self.stack) and RAW_MARKDOWN.search(data):
            self.raw.append(data.strip().replace('\n',' ')[:180])

pages={}
for path in root.rglob('*.html'):
    page=Page(); page.feed(path.read_text(encoding='utf-8')); pages[path.resolve()]=page
errors=[]
products=[p for p in pages if p.relative_to(root).parts[:1]==('projects',) and p.name=='index.html' and p.relative_to(root).as_posix() != 'projects/powerpad/index.html']
if len(products)!=EXPECTED: errors.append(f"Expected {EXPECTED} product pages; found {len(products)}")
for required in ('index.html','integrations/index.html','projects/powerpad/index.html','projects/8pm-partynite/index.html'):
    if (root/required).resolve() not in pages: errors.append(f"Missing {required}")
for path,page in pages.items():
    short=path.relative_to(root)
    for raw in page.raw: errors.append(f"{short}: unrendered Markdown: {raw}")
    if page.duplicates: errors.append(f"{short}: duplicate IDs: {sorted(page.duplicates)}")
    if page.details!=page.summaries: errors.append(f"{short}: mismatched details/summary count")
    if path in products and (page.h1!=1 or 'guide' not in page.ids):
        errors.append(f"{short}: missing or duplicate main product heading/guide")
    for href in page.links:
        u=urlsplit(href)
        if u.scheme or u.netloc: continue
        target=(root/unquote(u.path).lstrip('/')) if u.path.startswith('/') else (path.parent/unquote(u.path) if u.path else path)
        if target.is_dir(): target=target/'index.html'
        target=target.resolve()
        if not target.is_file():
            errors.append(f"{short}: broken local URL {href}"); continue
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
            errors.append(f"{short}: unknown fragment {href}")
print(f"Rendered {len(pages)} HTML pages, {len(products)} product guides, "
      f"{sum(p.details for p in pages.values())} disclosure panels, "
      f"{sum(p.tables for p in pages.values())} tables, "
      f"{sum(p.pre for p in pages.values())} code blocks.")
if errors:
    print("\n".join(sorted(set(errors))))
    sys.exit(1)
print("PASS: rendered Markdown, unique IDs, disclosure panels, and all local links/anchors.")
