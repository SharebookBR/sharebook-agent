# Loja Sharebook — venda de livros via dropshipping

> **Status:** Discovery / Backlog — prioridade a definir.
>
> **Valor potencial:** ampliar alcance e financiar a missão gratuita.
>
> **Esforço e risco:** a avaliar; dependência comercial, fiscal e operacional de terceiros.

## Visão

Adicionar venda de livros físicos novos ao Sharebook, sem substituir doações, downloads gratuitos ou o botão existente de afiliados Amazon. Preservar a North Star: ser o melhor hub de livros gratuitos do Brasil.

## Proposta inicial

- Começar com os 5 mil livros mais vendidos, selecionados conforme disponibilidade do parceiro; complementar a curadoria com buscas e solicitações internas.
- Preservar infraestrutura, marca, catálogo e URLs do Sharebook. Avaliar ofertas comerciais associadas a obras e edições por ISBN, sem adulterar histórico de doações.
- Não manter estoque, embalagem ou expedição próprios.
- Avaliar checkout próprio via dropshipping e comparar marketplace com parceiro responsável pela venda. Não prejudicar a experiência gratuita para induzir compras.

## Parceiros candidatos

- Catavento/Konekta: primeira hipótese de integração.
- Hubook, BOOKPartners, Disal e Amazon: alternativas a investigar.

As capacidades e condições comerciais precisam de confirmação direta; nenhuma parceria está aprovada.

## Checkpoint 2026-12-05 — Magalu Empresas / Estante Virtual

A vaquinha já viabilizou 12 novos exemplares de *O Código Da Vinci*. O Raffa entrou em contato com Magalu Empresas em 2026-12-05; aguardamos retorno. Este caso real é o farol do discovery: comprar os 12 exemplares via API e entregar diretamente aos beneficiários, sem estoque ou expedição do Sharebook. Não é necessário implementar loja, frontend ou backend: operar manualmente pelo Postman é suficiente.

### Pesquisa documental da sessão

- [API Marketplace Estante Virtual](https://gitlab.com/estantevirtual/api-marketplace): documentação voltada ao vendedor (produtos, estoque, preço, pedidos recebidos e etiquetas); não foi identificado endpoint de compra. Vigência e acesso não testados.
- [ReefAPI](https://reefapi.com/estante-virtual-api) e [Scavio](https://scavio.dev/docs/estantevirtual-seller-books): terceiros para consulta de catálogo/ofertas/frete; não demonstram capacidade de fechar compra.
- [Magalu Empresas — portal técnico Luizalabs](https://b2b-platform-docs.luizalabs.com/) e [integração gateway interno](https://institucional.magaluempresas.com.br/api-gateway-interno): pesquisa da sessão identificou fluxo B2B comprador com catálogo, disponibilidade, carrinho, cliente/endereço, frete, pagamento, pedido e acompanhamento; campanhas comerciais, homologação e modelos de gateway interno/externo. Canal Shopping e gateway interno são hipóteses preferenciais, não decisões comerciais aprovadas. Contratos HTTP completos, credenciais e execução real ainda não validados.
- Magalu Empresas passa a ser o candidato prioritário de investigação para este piloto, sem excluir os demais parceiros. Pertencer ao mesmo grupo da Estante Virtual não prova acesso ao seu catálogo.

### Próximas ações

- [ ] Aguardar retorno comercial e confirmar catálogo de livros novos/usados da Estante Virtual, campanha B2B, mínimos, taxas e condições de acesso.
- [ ] Confirmar compra centralizada pelo Sharebook com entrega a destinatários distintos, responsabilidades fiscais, privacidade/LGPD, devoluções e rastreamento.
- [ ] Obter credenciais de homologação e contratos HTTP oficiais; montar collection Postman sem versionar segredos ou dados pessoais.
- [ ] Validar SKU/ISBN, preço, estoque, frete e checkout; testar um pedido em homologação e, após aprovação humana, um pedido real antes dos demais. Evitar duplicidade em retries.
- [ ] Medir custo total por exemplar, prazo, esforço operacional e entrega; respeitar orçamento e compromisso da campanha. Não atrasar as doações indefinidamente por dependência comercial; alinhar alternativa de compra manual se necessário.
- [ ] Só após evidência real, avaliar automação e expansão para os 5 mil títulos.

Relacionado: [Piloto de vaquinha — livros em movimento](../done/piloto-pix-livros-em-movimento.md), Top 1. O discovery da loja continua sem prioridade de implementação definida.

## Discovery

- [ ] Confirmar entrega direta ao consumidor, documentação de API, sandbox, catálogo, ranking de vendas, direitos sobre metadados e capas, estoque, preços, frete, pedidos e rastreamento.
- [ ] Levantar descontos, taxas, mínimos, capital de giro e margem de contribuição após tributos, pagamentos, frete e devoluções.
- [ ] Definir vendedor legal, emissão fiscal, atendimento, cancelamentos, trocas, extravios, LGPD e responsabilidades perante o consumidor.
- [ ] Validar seleção dos 5 mil títulos, sincronização, disponibilidade, deduplicação e SEO.
- [ ] Propor MVP, arquitetura, critérios de sucesso e impacto sobre a experiência gratuita.

## Critério de conclusão

Apresentar recomendação fundamentada de parceiro e modelo, viabilidade econômica e técnica, riscos e proposta de MVP para aprovação humana. Não iniciar implementação, contratação ou alterações em produção nesta etapa.
