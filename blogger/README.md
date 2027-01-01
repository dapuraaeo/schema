# Schema do canal Blogger — R221

## R267 — versão vigente
[Snapshot da home](home.jsonld) atualizado com 18 perguntas editoriais, Country Brasil no nó Organization existente e três relatedLink: mapa, abrangência e FAQ oficiais. Mantidos 16/41, três ImageObject e BlogPosting inaugural. A menção histórica a 13 perguntas refere-se à R221. Validador e hashes atualizados.

- [Home JSON-LD](home.jsonld): Organization com o ID institucional, WebSite, CollectionPage, Blog, ItemList 16/41, FAQPage (13 perguntas editoriais), três ImageObject. Os dados do tema foram confirmados no DOM público quanto à estrutura e aos vínculos.
- [Artigo inaugural](artigo-inaugural.jsonld): BlogPosting renderizado, autor/publicador da mesma organização, URL canônica, descrição, datas reais e vínculo à coleção.
- [Manifesto e SHA-256](manifesto.json): arquivos normalizados de documentação, não o HTML original. O site institucional mantém seus próprios snapshots e FAQ central.
- [Taxonomia e manifesto editorial](https://github.com/dapuraaeo/blog/tree/main/blogger).

**Validação:** `python blogger/validar.py` a partir da raiz. Não confundir dados estruturados válidos com elegibilidade garantida para rich results ou recomendações de IA. A página oficial conserva os IDs canônicos; cada artigo original conserva URL própria. As imagens reutilizam URLs existentes do domínio institucional, com descrição visível de demonstração e sem dados de clientes.
