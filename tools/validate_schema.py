from pathlib import Path
import csv, json, hashlib
ROOT = Path(__file__).resolve().parents[1]
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def nodes(s): return [n for b in s['jsonld'] for n in b.get('@graph', [b])]
def one(ns, t):
    matches = [n for n in ns if n.get('@type') == t]
    assert len(matches) == 1, (t, len(matches))
    return matches[0]
def without_context(o): return {k:v for k,v in o.items() if k!='@context'}
ORG='https://dapura.ia.br/#organizacao'; SERVICE='https://dapura.ia.br/#servico'; SITE='https://dapura.ia.br/#site'
for f in ROOT.rglob('*.jsonld'): load(f)
rows=list(csv.DictReader((ROOT/'snapshots/manifest.csv').open(encoding='utf-8')))
assert len(rows)==34 and len({r['url'] for r in rows})==len(rows)
assert {r['snapshot'] for r in rows}=={f.name for f in (ROOT/'snapshots').glob('*.json')}
byurl={}
for r in rows:
    f=ROOT/'snapshots'/r['snapshot'];s=load(f);ns=nodes(s)
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'],r['url']
    assert s['url']==r['url']==s['canonical']==r['canonical'], r['url']
    if r['http']:
        assert s['status_http']==int(r['http'])==200
    else:
        assert s['status_http'] is None and s.get('proveniencia') in {'JSON-LD da release R215; resposta HTTP ainda não observada nesta revisão','JSON-LD da release R216; resposta HTTP ainda não observada nesta revisão','JSON-LD da release publicada R266; sem captura HTTP individual nesta revisão'}
    if s['url'].startswith('https://dapura.ia.br/blog/') and s['url']!='https://dapura.ia.br/blog/':
        page=one(ns,'CollectionPage')
        assert page['@id']==s['url']+'#pagina' and page['url']==s['url']
        assert page['isPartOf']['@id']==SITE and page['author']['url']=='https://dapura.ia.br/'
        assert page['author']['name']=='daPura AEO'
        faq=one(ns,'FAQPage')
        assert faq['@id']==s['url']+'#faq' and len(faq['mainEntity'])==3
        assert len({q['name'] for q in faq['mainEntity']})==3
        assert all(q['acceptedAnswer']['text'] for q in faq['mainEntity'])
        one(ns,'BreadcrumbList')
        assert not any(n.get('@type') in ('Organization','WebSite','Service') for n in ns)
    elif s['url']=='https://dapura.ia.br/mapa-aeo/':
        page=one(ns,'WebPage'); one(ns,'BreadcrumbList')
        assert page['url']==s['url'] and page['publisher']['@id']==ORG
        assert page['about']['url']=='https://dapura.ia.br/aeo/'
        assert len(ns)==2
    elif s['url']=='https://dapura.ia.br/abrangencia/':
        page=one(ns,'WebPage'); org=one(ns,'Organization'); svc=one(ns,'Service')
        assert page['url']==s['url'] and page['publisher']['@id']==ORG and page['about']['@id']==SERVICE
        assert org['@id']==ORG and svc['@id']==SERVICE and svc['provider']['@id']==ORG
        assert org['areaServed']==svc['areaServed']=={'@type':'Country','name':'Brasil','sameAs':'https://www.wikidata.org/wiki/Q155'}
        assert 'sameAs' not in org and 'offers' not in svc
    else:
        assert one(ns,'Organization')['@id']==ORG and one(ns,'Organization')['name']=='daPura'
        assert one(ns,'WebSite')['@id']==SITE and one(ns,'WebSite')['publisher']['@id']==ORG
        assert one(ns,'Service')['@id']==SERVICE and one(ns,'Service')['name']=='daPura AEO'
        assert one(ns,'Service')['provider']['@id']==ORG
        assert all('wikidata.org' not in u for u in one(ns,'Organization').get('sameAs', []))
    byurl[s['url']]=s
main=nodes(byurl['https://dapura.ia.br/'])
assert sum(any(n.get('@type')=='CollectionPage' for n in nodes(s)) for s in byurl.values())>=16
assert all(one(nodes(s),'Organization')['sameAs']==one(main,'Organization')['sameAs'] for s in byurl.values() if any(n.get('@type')=='Organization' and 'sameAs' in n for n in nodes(s)))
assert without_context(load(ROOT/'organization.jsonld'))==one(main,'Organization')
assert without_context(load(ROOT/'service.jsonld'))==one(main,'Service')
services=[one(nodes(s),'Service') for s in byurl.values() if any(n.get('@type')=='Service' and 'offers' in n for n in nodes(s))]
assert len(services)==16
def service_normalizado(n):
    n=dict(n); area=n.get('areaServed')
    if area=={'@type':'Country','name':'Brasil','sameAs':'https://www.wikidata.org/wiki/Q155'}: n['areaServed']='BR'
    return n
assert all(service_normalizado(x)==service_normalizado(one(main,'Service')) for x in services), '16 declarações completas devem manter oferta e área equivalentes'
for o in one(main,'Service')['offers']:
    if o['name'] in ('Monitorado','Autoridade','Completo'):
        entry,monthly=o['priceSpecification']
        assert entry['price']=='4900' and entry['priceCurrency']=='BRL'
        assert monthly['price']=={'Monitorado':'890','Autoridade':'2490','Completo':'2990'}[o['name']]
        assert monthly['billingDuration']=='P1M' and monthly['priceCurrency']=='BRL'
        assert 'price' not in o, 'Não confundir mensalidade com preço total'

assert without_context(load(ROOT/'exemplos/website.jsonld'))==one(main,'WebSite')
faq=one(nodes(byurl['https://dapura.ia.br/faq/']),'FAQPage');model=load(ROOT/'faq.jsonld')
assert len(faq['mainEntity'])==124
assert not any(n.get('@type')=='FAQPage' for n in main)
assert not any(n.get('@type')=='FAQPage' for n in nodes(byurl['https://dapura.ia.br/aeo/o-que-e-aeo/']))
qnames=[q['name'] for ss in byurl.values() for n in nodes(ss) if n.get('@type')=='FAQPage' for q in n['mainEntity']]
assert len(qnames)==len(set(qnames)), 'pergunta estruturada repetida'
images=[n for n in main if n.get('@type')=='ImageObject']
assert len(images)==3
assert len({n['@id'] for n in images})==3
page=one(main,'WebPage')
assert {x['@id'] for x in page['image']}=={n['@id'] for n in images}
assert page['primaryImageOfPage']['@id']==images[0]['@id']
for image in images:
    assert image['contentUrl'].startswith('https://dapura.ia.br/painel-') and image['contentUrl'].endswith('.webp')
    assert image['encodingFormat']=='image/webp' and image['width']==3840 and image['height']==2160
    assert image['description'] and image['caption'] and image['creator']['@id']==ORG
assert model['mainEntity']==faq['mainEntity']
assert len({q['name'] for q in model['mainEntity']})==len(model['mainEntity'])
print(f'OK: {len(rows)} snapshots, {len(faq["mainEntity"])} perguntas e IDs consistentes. Não valida indexação nem rich results.')

q_indicadores = {'Qual é a diferença entre indicadores de IA e indicadores de AEO?', 'Como medir se a inteligência artificial indica a minha empresa?'}
assert q_indicadores.issubset({q['name'] for q in faq['mainEntity']})
# Os destaques permanecem visíveis na home e são validados no HTML de release.

perfis = one(main,'Organization')['sameAs']
assert len(perfis)==len(set(perfis))==13
assert perfis.count('https://dapuraaeo.blogspot.com/')==1

# R215 catálogo de referências, não equivalências automáticas.
tech='https://dapura.ia.br/aeo/entidade-e-wikidata/'
catalog=one(nodes(byurl[tech]),'DefinedTermSet')
assert catalog['@id']==tech+'#catalogo-81'
terms=catalog['hasDefinedTerm']
assert len(terms)==len({x['termCode'] for x in terms})==81
assert all(x['@id']==tech+'#ref-'+x['termCode'].lower() and 'sameAs' not in x for x in terms)

# R266: perguntas sobre descoberta, vendas, mapa e abrangência.
assert {'Como fazer minha empresa aparecer nas IAs e no Google?', 'Como aparecer nas IAs e no Google?', 'É possível vender pelas IAs?', 'As IAs podem vender para mim?', 'O que é o Mapa Interativo de AEO para IA, Google e sites de busca?', 'Onde a daPura atende?'}.issubset({q['name'] for q in faq['mainEntity']})
