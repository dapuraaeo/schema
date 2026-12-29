# Snapshots verificáveis do HTML público
Captura de 2026-12-28 das 32 páginas do sitemap oficial: 16 rotas gerais e 16 páginas-pilar. Preservam os blocos JSON-LD exatamente como declarados no HTML, não são código de implantação. O manifesto inclui SHA-256; a captura não comprova indexação nem resultados enriquecidos. Os pilares declaram CollectionPage, BreadcrumbList e FAQPage (3 perguntas cada); referenciam o WebSite por ID, sem duplicar Organization, WebSite ou Service.

## Reconferência de 2026-12-29
32 URLs novamente retornaram HTTP 200, canonical próprio e um H1. Atualizados apenas 12 snapshots cujo JSON-LD mudou; os demais preservam a data de sua captura equivalente. O manifesto contém hashes individuais. FAQ central: 101 pares pergunta/resposta conferidos com HTML, incluindo mudanças de prazo e pagamento. Ver [auditoria de consistência da oferta](../mapeamento/consistencia-oferta.md).
