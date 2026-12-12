from pathlib import Path
from html.parser import HTMLParser
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.chapter = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        if tag == 'article' and 'chapter' in a.get('class', '').split():
            self.chapter += 1
paths = ["fondations/cadrage","fondations/collecte","fondations/architecture","fondations/eda","fondations/qualite","fondations/transformation","analytics/analyse","analytics/bi","intelligence/ml","intelligence/genai","intelligence/production"]
for path in paths:
    p = Path('site') / path / 'index.html'
    assert p.exists(), p
    parser = Page()
    parser.feed(p.read_text(encoding='utf-8'))
    assert parser.chapter == 1, p
for path, ids in {'fondations/qualite':['qdup','qrows'],'analytics/bi':['site-filter','dashchart'],'intelligence/ml':['ml-choice','ml-result'],'suivi':['tracker-stages','save-group','export-csv']}.items():
    parser = Page()
    parser.feed((Path('site') / path / 'index.html').read_text(encoding='utf-8'))
    assert set(ids) <= parser.ids, (path, ids)
home = Path('site/index.html').read_text(encoding='utf-8')
assert 'Data Project Engineering' in home
for path in paths:
    assert path + '/' in home, path
print('11 chapitres, accueil, 3 laboratoires et suivi : vérifiés')
