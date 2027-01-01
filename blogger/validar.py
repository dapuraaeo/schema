from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
m=json.loads((p/'manifesto.json').read_text())
for x in m: assert hashlib.sha256((p/x['arquivo']).read_bytes()).hexdigest()==x['sha256']
h=json.loads((p/'home.jsonld').read_text())
a=json.loads((p/'artigo-inaugural.jsonld').read_text())
g=h['@graph']; by_id={x['@id']:x for x in g}
org='https://dapura.ia.br/#organizacao'; blog='https://dapuraaeo.blogspot.com/'
assert len(by_id)==len(g)
assert by_id[org]['@type']=='Organization'
assert by_id[org]['areaServed']=={'@type':'Country','name':'Brasil'}
assert set(by_id[blog+'#pagina']['relatedLink'])=={'https://dapura.ia.br/mapa-aeo/','https://dapura.ia.br/abrangencia/','https://dapura.ia.br/faq/'}
l=by_id[blog+'#topicos']; assert l['numberOfItems']==len(l['itemListElement'])==16
assert sum(x['item']['numberOfItems'] for x in l['itemListElement'])==41
assert all(x['item']['numberOfItems']==len(x['item']['itemListElement']) for x in l['itemListElement'])
faq=next(x for x in g if x['@type']=='FAQPage'); assert len(faq['mainEntity'])==18
images=[x for x in g if x['@type']=='ImageObject']; assert len(images)==3
assert all(x['contentUrl'].startswith('https://dapura.ia.br/painel-') for x in images)
assert a['author']['@id']==a['publisher']['@id']==org
assert a['isPartOf']['@id']==blog+'#blog' and a['mainEntityOfPage']['@id']==a['url']
assert a['@id']==a['url']+'#artigo'
print('OK: integridade, identidade, 16/41, FAQ, imagens e artigo.')
