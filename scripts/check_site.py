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
paths += ['fondations/manquantes','fondations/doublons','fondations/aberrantes','fondations/formats']
for path in paths:
    p = Path('site') / path / 'index.html'
    assert p.exists(), p
    parser = Page()
    parser.feed(p.read_text(encoding='utf-8'))
    assert parser.chapter == 1, p
for path, ids in {'fondations/qualite':['qdup','qrows'],'fondations/eda':['eda-slider','eda-chart'],'fondations/manquantes':['missing-slider','missing-chart'],'fondations/doublons':['duplicate-method','duplicate-rows'],'fondations/aberrantes':['outlier-slider','outlier-chart'],'analytics/bi':['site-filter','dashchart'],'intelligence/ml':['ml-choice','ml-result'],'suivi':['tracker-stages','save-group','export-csv']}.items():
    parser = Page()
    parser.feed((Path('site') / path / 'index.html').read_text(encoding='utf-8'))
    assert set(ids) <= parser.ids, (path, ids)
home = Path('site/index.html').read_text(encoding='utf-8')
assert 'Data Project Engineering' in home
for path in paths[:11]:
    assert path + '/' in home, path
print('15 chapitres, accueil, 7 laboratoires et suivi : vérifiés')

for path, ids in {'maths/centre':['centre-slider','centre-chart'],'maths/dispersion':['iqr-slider','iqr-chart'],'maths/probabilites':['bayes-slider'],'fondations/manquantes':['impute-method','impute-chart'],'fondations/doublons':['duplicate-method','duplicate-rows'],'intelligence/prompt':['pr-build','pr-output']}.items():
    p = Path('site') / path / 'index.html'
    assert p.exists(), p
    parser = Page()
    parser.feed(p.read_text(encoding='utf-8'))
    assert set(ids) <= parser.ids, (path, ids)
for path in ['maths','maths/correlation','cycle','fondations/aberrantes','fondations/formats']:
    assert (Path('site')/path/'index.html').exists(), path
print('Rappels mathématiques, cycle, nettoyage détaillé et prompt engineering présents.')

for path in ['intelligence/prompt-techniques','intelligence/prompt-atelier']:
    assert (Path('site')/path/'index.html').exists(), path
print('Sous-chapitres Prompt Engineering : vérifiés.')

for path in ["business/marche","business/concurrence","business/validation","business/canvas","business/pricing","business/gtm","architecture/modeles","architecture/stockage","architecture/dimensionnel","pipelines/etl","pipelines/streaming","bigdata/fondements","bigdata/spark-kafka","risques/gouvernance","risques/cartographie","risques/reglementation","risques/frameworks","risques/checklist","production/ops","glossaire"]:
    assert (Path('site')/path/'index.html').exists(), path
parser = Page()
parser.feed((Path('site')/'glossaire/index.html').read_text(encoding='utf-8'))
assert {'dpe-glossary-search','dpe-glossary','dpe-glossary-count'} <= parser.ids
print('Nouveaux chapitres et glossaire : vérifiés.')
