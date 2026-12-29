# Consistência dos nós Service — 29/12/2026

Fonte canônica: https://dapura.ia.br/aeo/ · https://dapura.ia.br/aeo/precos/ · https://dapura.ia.br/.

O nó Service com @id https://dapura.ia.br/#servico da home, página de serviço e preços descreve quatro frentes, condições de 21 dias e início mensal, volume de 52 conteúdos + 20 roteiros adicionais no plano Completo, sem garantia de resultado. O FAQ central contém as condições atualizadas. O modelo service.jsonld reproduz o nó observado na home, sem inventar propriedades. Os valores continuam R$ 1.490 (auditoria), R$ 4.900 (implementação), R$ 890 / R$ 2.490 / R$ 2.990 (mensalidades); a representação numérica das mensalidades em Offer deve ser interpretada com a periodicidade e a implantação adicional exibidas na página de preços. Não declarar resultados esperados como certificações ou avaliações comprovadas.

## Histórico: diferenças observadas na primeira verificação (resolvidas na segunda captura)

A igualdade de @id indica a mesma entidade; descrições curtas podem ser complementares, mas recomenda-se harmonização canônica das condições comerciais e descrições pertencentes ao mesmo objeto e verificação da periodicidade de cada oferta no site. Não alterar snapshots para simular correção não implantada.

| URL | Campos divergentes do nó canônico |
|---|---|
| https://dapura.ia.br/aeo/o-que-e-aeo/ | offers |
| https://dapura.ia.br/aeo/geo-e-seo-para-ia/ | description, offers |
| https://dapura.ia.br/aeo/grafo-semantico/ | description, offers |
| https://dapura.ia.br/aeo/como-aparecer-no-chatgpt/ | description, offers |
| https://dapura.ia.br/aeo/entidade-e-wikidata/ | description, offers |
| https://dapura.ia.br/aeo/auditoria/ | description |
| https://dapura.ia.br/case-doctoramo/ | description |
| https://dapura.ia.br/blog/ | description |
| https://dapura.ia.br/missao-visao-valores/ | description |
| https://dapura.ia.br/termos-de-uso/ | description |
| https://dapura.ia.br/privacidade/ | description |
| https://dapura.ia.br/observatorio/ | description |

A captura não demonstra indexação, rich results ou classificação. Não criar uma Service distinta por frente, pois as frentes integram os planos comerciais existentes.

## Resultado pós-correção (29/12/2026)
Nova captura: 32/32 HTTP 200, canonical declarado próprio e 1 H1. Todos os 16 nós Service são estruturalmente iguais, inclusive 12 rotas anteriormente divergentes. As 16 páginas-pilar permanecem com suas marcações locais. Nas três ofertas recorrentes o site utiliza PriceSpecification para a implantação de R$ 4.900 e UnitPriceSpecification com valores 890 / 2490 / 2990 BRL e período P1M; não usa mensalidade como preço total da Offer. Projeções de 6, 12 e 24 meses condicionadas ao plano e à continuidade, não resultados comprovados.
Ressalva textual pontual: a Offer Essencial afirma corretamente “sem mensalidade”, mas a descrição da sua PriceSpecification ainda inclui “adicional à mensalidade”; o pagamento correto da oferta é único, R$ 4.900 à vista. Recomenda-se remover essa expressão somente da especificação do Essencial. A captura conserva a declaração real, sem fabricar correção. O validador verifica a coerência estrutural e os valores, não validade externa nem rich results.
