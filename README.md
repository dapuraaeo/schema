# Schema — daPura AEO

Modelos públicos de dados estruturados (Schema.org / JSON-LD) usados como referência de AEO. São exemplos: adapte aos dados reais e visíveis da página. Nunca declare no schema o que a página não mostra.

- Site: https://dapura.ia.br · Semântica: https://github.com/dapuraaeo/semantica · Docs: https://github.com/dapuraaeo/docs

## Organization (entidade)

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "daPura AEO",
  "url": "https://dapura.ia.br",
  "email": "contato@dapura.ia.br",
  "sameAs": [
    "https://github.com/dapuraaeo",
    "https://www.linkedin.com/company/dapuraaeo",
    "https://www.instagram.com/dapuraaeo/",
    "https://x.com/dapuraaeo",
    "https://www.reddit.com/user/dapuraaeo/",
    "https://br.pinterest.com/dapuraaeo/",
    "https://www.youtube.com/@dapuraaeo",
    "https://www.tiktok.com/@dapuraaeo",
    "https://medium.com/@dapuraaeo",
    "https://dapuraaeo.substack.com/",
    "https://bsky.app/profile/dapuraaeo.bsky.social"
  ]
}
```

## WebSite + Blog

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "daPura AEO",
  "url": "https://dapura.ia.br",
  "inLanguage": "pt-BR"
}
```

Blog: https://dapura.ia.br/blog/ (índice em https://github.com/dapuraaeo/blog).

## FAQPage

Use somente perguntas e respostas visíveis na página (ex.: https://dapura.ia.br/faq/).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [{
    "@type": "Question",
    "name": "O que é AEO?",
    "acceptedAnswer": {"@type": "Answer", "text": "AEO (Answer Engine Optimization) é otimizar a presença da empresa para ser encontrada, entendida e citada por assistentes de IA."}
  }]
}
```

## Service

Declare serviços reais (auditoria, identidade, estrutura, resposta, presença e medição) com `provider` apontando para a Organization acima. Preços só quando públicos e atuais: https://dapura.ia.br/planos/

## Plugue Wikidata

Sem `sameAs` de Wikidata enquanto não houver item com notabilidade comprovável. Ver https://github.com/dapuraaeo/semantica.

## Regras

- Sem segredos, tokens, dados de clientes ou avaliações inventadas.
- Validar antes de publicar (validador de Schema.org / Rich Results) e manter site, schema e perfis consistentes.
