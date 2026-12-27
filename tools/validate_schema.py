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
assert rows and len({r['url'] for r in rows})==len(rows)
assert {r['snapshot'] for r in rows}=={f.name for f in (ROOT/'snapshots').glob('*.json')}
byurl={}
for r in rows:
    f=ROOT/'snapshots'/r['snapshot'];s=load(f);ns=nodes(s)
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'],r['url']
    assert s['url']==r['url']==s['canonical']==r['canonical'], r['url']
    assert s['status_http']==int(r['http'])==200
    assert one(ns,'Organization')['@id']==ORG and one(ns,'Organization')['name']=='daPura'
    assert one(ns,'WebSite')['@id']==SITE and one(ns,'WebSite')['publisher']['@id']==ORG
    assert one(ns,'Service')['@id']==SERVICE and one(ns,'Service')['name']=='daPura AEO'
    assert one(ns,'Service')['provider']['@id']==ORG
    assert all('wikidata.org' not in u for u in one(ns,'Organization').get('sameAs', []))
    byurl[s['url']]=s
main=nodes(byurl['https://dapura.ia.br/'])
assert without_context(load(ROOT/'organization.jsonld'))==one(main,'Organization')
assert without_context(load(ROOT/'service.jsonld'))==one(main,'Service')
assert without_context(load(ROOT/'exemplos/website.jsonld'))==one(main,'WebSite')
faq=one(nodes(byurl['https://dapura.ia.br/faq/']),'FAQPage');model=load(ROOT/'faq.jsonld')
assert model['mainEntity']==faq['mainEntity']
assert len({q['name'] for q in model['mainEntity']})==len(model['mainEntity'])
print(f'OK: {len(rows)} snapshots, {len(faq["mainEntity"])} perguntas e IDs consistentes. Não valida indexação nem rich results.')
