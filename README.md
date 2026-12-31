# Schema — daPura AEO
A empresa é **daPura** (Organization), o serviço é **daPura AEO** (Service), e o site é daPura AEO (WebSite). A fonte canônica é https://dapura.ia.br/. Nunca crie um segundo identificador para a mesma entidade.

| Nó | Identificador estável |
|---|---|
| Organization | https://dapura.ia.br/#organizacao |
| WebSite | https://dapura.ia.br/#site |
| Service | https://dapura.ia.br/#servico |

Os arquivos organization.jsonld, service.jsonld, faq.jsonld e exemplos/website.jsonld reproduzem os respectivos nós observados no HTML em 28/12/2026 (o FAQ recebe ID absoluto equivalente ao relativo). A pasta snapshots conserva os blocos originais das 32 páginas do sitemap, incluindo 16 páginas-pilar e o Observatório. O exemplo BlogPosting é estritamente didático, não um artigo publicado.

- Serviço: https://dapura.ia.br/aeo/
- Planos: https://dapura.ia.br/aeo/precos/
- Diagnóstico/auditoria: https://dapura.ia.br/aeo/auditoria/
- FAQ (118 perguntas): https://dapura.ia.br/faq/
- Mapeamento: [mapeamento.md](mapeamento.md).
- Wikidata: conector preparado; nenhum item ou QID da empresa nesta etapa.

Validar JSON, correspondência com texto visível, consistência dos IDs e links, antes de qualquer release. Schema não garante citação ou posição. Documentação oficial: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide e https://schema.org/.

## Biblioteca temática
[Mapa dos 16 pilares](https://github.com/dapuraaeo/blog/blob/main/pilares/README.md). Cada pilar tem CollectionPage, BreadcrumbList e FAQPage com três perguntas; as 48 perguntas locais são adicionais ao FAQ central da captura original (101 perguntas). O site é a fonte canônica. O autor declarado nos pilares ainda utiliza nome/URL em vez de @id: preservar no snapshot e recomendar alinhamento futuro ao ID institucional, não inventar marcação. Observatório: corrigir em futura implantação a descrição WebPage atualmente reaproveitada do blog.

## Revisão de 29/12/2026
O Service canônico, os snapshots alterados e o FAQ central refletem as inclusões publicadas. [Consistência da oferta](mapeamento/consistencia-oferta.md) diferencia o nó canônico de divergências observadas em rotas secundárias; não é alteração no site.

## Harmonização confirmada (segunda revisão de 29/12/2026)
As 12 divergências registradas anteriormente foram resolvidas na matriz Service. Os 16 nós são iguais e o validador confere os componentes de preço recorrente. O [registro de consistência](mapeamento/consistencia-oferta.md) mantém histórico e a ressalva textual restante.

## Revisão de 30/12/2026
FAQ central com 110 perguntas pareadas; 12 no destaque da home e três ImageObject vinculados ao WebPage, com conteúdo demonstrativo. Nenhuma mudança nos IDs da Organization, Service e WebSite. [Painel público](https://dapura.ia.br/#painel-a-vista) · [FAQ](https://dapura.ia.br/faq/#portal-do-cliente). A rota da Área do Cliente não é conteúdo indexável.

## Segunda revisão de 30/12/2026 — R146
FAQ central com 112 perguntas e destaques da home com 14, incluindo duas novas perguntas sobre indicadores de IA, indicadores de AEO e taxa de recomendação. Cinco snapshots registram as descrições atualizadas da home, FAQ, auditoria, observatório e pilar de monitoramento. IDs canônicos, dezesseis Services idênticos e os três ImageObject da home preservados. Snapshot, manifesto e validador atualizados em conjunto.

## Revisão de 30/12/2026 — Blogger, diagnóstico e Painel à Vista
O Blogger oficial (https://dapuraaeo.blogspot.com/) integra o sameAs da Organization em 16 rotas publicadas. Foram conferidos os 32 snapshots com os blocos JSON-LD da versão publicada; somente 16 mudaram, exclusivamente pelo novo canal. O formulário e a posição da seção Painel à Vista mudaram no HTML, sem alterar IDs, FAQPage, Service ou ImageObject. [Dossiê do diagnóstico](https://github.com/dapuraaeo/docs/blob/main/paginas/aeo__auditoria.md) · [Painel à Vista](https://dapura.ia.br/#painel-a-vista). Sem alegar indexação, resultados de presença em IA ou homologação em todos os dispositivos.

## R215 — arquitetura, navegação e intenção

R215 — 2026-12-31. HTML comparado à fonte R215; o estado HTTP das alterações depende de conferência pública. Esta referência não comprova indexação nem desempenho.

[Arquitetura semântica oficial](https://dapura.ia.br/aeo/entidade-e-wikidata/#arquitetura-semantica): 3 níveis, 16 eixos, 8 grafos, 51 relações tipadas, 172 registros conceituais e 81 QIDs distintos registrados; vínculo editorial não equivale à identidade Wikidata. [Catálogo de referências](https://dapura.ia.br/aeo/entidade-e-wikidata/#catalogo-81).

[Biblioteca temática](https://dapura.ia.br/blog/): 16 grupos (pilares), 41 subgrupos com âncoras próprias e 1.000 temas/lemas planejados, não artigos publicados. O [mapa único de subgrupos e exemplos de intenção](https://github.com/dapuraaeo/blog/blob/main/pilares/subgrupos.csv) organiza consultas de clientes como hipóteses editoriais, não volumes medidos.

[FAQ central](https://dapura.ia.br/faq/): 118 perguntas; 48 FAQs locais (3 em cada pilar) e 14 destaques na home. Não confundir as três contagens.

## R216 — coerência do FAQ

Fonte R216 integralmente comparada; HTTP não confirmado nesta revisão. O FAQ central preserva 118 pares visíveis/estruturados; os 14 destaques da home e as 4 perguntas da página [O que é AEO?](https://dapura.ia.br/aeo/o-que-e-aeo/) continuam visíveis, mas não repetidos em FAQPage. Mantidas 48 perguntas locais únicas dos pilares e demais perguntas contextuais. Sem alegação de ganho de ranking, indexação ou rich result.

## R221 — integração editorial do Blogger

[Schema e evidências do Blogger](blogger/README.md).

Canal público complementar, mesma entidade institucional e taxonomia de 16 grupos/41 subgrupos; artigos originais, não cópia do site. [Indicadores de IA e AEO](https://dapuraaeo.blogspot.com/#indicadores) referenciam o Painel à Vista oficial. Sem alterações nos QIDs nem promessa de indexação ou resultados.
