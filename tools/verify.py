"""Check a Hugo build using only the Python standard library."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys, json, zipfile, re

root = Path(sys.argv[1] if len(sys.argv)>1 else 'public').resolve()
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.h1 = set(), [], 0
        self.feed(path.read_text(encoding='utf8'))
    def handle_starttag(self, tag, pairs):
        attr = dict(pairs)
        if 'id' in attr:
            assert attr['id'] not in self.ids, attr
            self.ids.add(attr['id'])
        if tag == 'h1':
            self.h1 += 1
        for key in ['href','src']:
            if key in attr:
                url = urlsplit(attr[key])
                if not url.scheme:
                    self.links.append(url)
                else:
                    assert url.scheme in ('https','mailto') and key != 'src', attr
pages = {f:Page(f) for f in root.rglob('index.html') if f!=root/'en/index.html'}
assert len(pages)==20, len(pages)
for path, page in pages.items():
    assert page.h1==1, path
    for link in page.links:
        dest=(path.parent/unquote(link.path)).resolve() if link.path else path
        if dest.is_dir():
            dest = dest/'index.html'
        assert dest.is_relative_to(root) and dest.is_file(), (path,link)
        if link.fragment:
            assert unquote(link.fragment) in pages[dest].ids,(path,link)
    if 'zh' not in path.relative_to(root).parts:
        assert root/'zh'/path.relative_to(root) in pages
version=re.search(r'^version = "([^"]+)"',Path('hugo.toml').read_text(),re.M).group(1)
base='https://github.com/jaspershen-lab/evidentia/releases'
packages=json.loads(Path('data/packages.json').read_text())
assert {p['platform'] for p in packages}=={'mac-arm64','win-x64'}
for language in ('', 'zh'):
    for section in ('', 'start'):
        html=(root/language/section/'index.html').read_text()
        assert f'href="{base}/tag/v{version}"' in html
        prefix=f'{base}/download/v{version}/'
        assert f'href="{prefix}SHA256SUMS.txt"' in html
        for item in packages:
            name=f"Evidentia-{version}-{item['platform']}.zip"
            assert html.count(f'href="{prefix}{name}"')==1, name
            if section:
                assert re.fullmatch('[a-f0-9]{64}',item['sha256'])
                assert item['sha256'] in html and html.count(name)>=2
cases=json.loads(Path('data/cases.json').read_text(encoding='utf8'))
assert len({c['doi'] for c in cases})==len({c['notice'] for c in cases})==18
for c in cases:
    assert c['doi']!=c['notice'] and all(c[k].startswith('10.') for k in ('doi','notice'))
    for f in c['files']:
        assert re.fullmatch('[0-9a-f]{64}',f['sha']) and urlsplit(f['url']).hostname in ('www.nature.com','static-content.springer.com','journals.plos.org')
    for lang in ('en','zh'):
        assert c['id'] in pages[root/('' if lang=='en' else 'zh')/'cases/index.html'].ids
        assert all(c[lang][:3])
with zipfile.ZipFile(root/'downloads/practice.zip') as z:
    assert len(z.namelist())==7
    for name in z.namelist():
        assert Path(name).name==name and z.read(name)==(root/'downloads'/name).read_bytes()
print('OK',len(pages),'pages,',sum(len(p.links) for p in pages.values()),'local links,',len(cases),'cases and 7 practice files')
