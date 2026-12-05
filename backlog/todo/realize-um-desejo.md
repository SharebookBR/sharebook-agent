# Realize um desejo — doação individual financiada via Pix

## Estado — 2026-12-05

Discovery, prioridade a definir; sem implementação autorizada. Nova modalidade de doação, complementar à doação tradicional e à Lista de Desejos v1 (sob responsabilidade do Josué). Não duplicar nem alterar o trabalho dele sem alinhamento.

## Origem e hipótese

A [vaquinha de O Código Da Vinci](piloto-pix-livros-em-movimento.md) demonstrou mobilização financeira: 122 solicitações, um exemplar original e 12 novos exemplares viabilizados, 13 beneficiários no total. Entregas dos novos exemplares ainda pendentes. Hipótese seguinte: histórias individuais e um Pix simples reduzem o atrito para quem quer doar, mesmo sem possuir o livro.

## Decisões de produto

- **Doe um livro:** fluxo tradicional preservado; usuário pode solicitar N livros físicos sem limite.
- **Realize um desejo:** nova modalidade; até três livros físicos na Lista de Desejos por usuário, com priorização pessoal. Reutilizar a base da v1, sem criar uma lista concorrente.
- Página do livro: seção de pessoas que desejam muito o exemplar, histórias individuais autorizadas e anonimizadas, CTA para financiar livro + frete via Pix.
- Seção de pessoas beneficiadas, histórias e curtidas para celebrar conquistas. Diferenciar financiamento confirmado, compra, envio e recebimento efetivo.
- O doador escolhe um desejo específico; confirmação do Pix garante o financiamento, não equivale à entrega.
- O Sharebook coordena compra e entrega direta, sem expor endereço ao doador e sem estoque ou expedição próprios.

## Proteções e propostas a validar

- Consentimento explícito e revogável para publicação; moderação e remoção de identificadores diretos/indiretos; nunca condicionar atendimento à exposição nem incentivar competição de sofrimento.
- Proposta: liberar vaga na lista após recebimento do exemplar, não imediatamente após Pix. Confirmar regra com Raffa; permitir substituir desejos não financiados.
- Cotar preço, estoque e frete antes do Pix; reservar temporariamente o desejo durante checkout, confirmar pagamento via fonte confiável, conciliar e impedir financiamento/compra duplicados com idempotência e controle de concorrência.
- Definir tratamento de expiração, variação de preço, indisponibilidade, cancelamento, reembolso e falhas de entrega. Validar responsabilidades fiscais, LGPD e condições do parceiro e provedor de pagamentos.
- Curtidas sem exposição de identidade; definir autenticação e proteção contra abuso.

## Dependências e sequência

1. Concluir entrega e prestação de contas do piloto atual.
2. Validar [Magalu Empresas / Estante Virtual](loja-sharebook-dropshipping.md) com os 12 exemplares, manualmente via Postman, se houver acesso e viabilidade; não atrasar a campanha indefinidamente. Credenciais, catálogo, condições comerciais e checkout real ainda não comprovados.
3. Alinhar evolução com Josué e Raffa; preservar a v1 conectiva sem pagamento.
4. Após validação, desenhar MVP de financiamento individual e fluxo de compra/entrega, com automação progressiva. Nenhum desenvolvimento da integração antes da prova operacional.

## Métricas propostas

Conversão de visualização de história em Pix confirmado, desejos financiados e recebidos, tempo até financiamento/entrega, custo total por exemplar, esforço operacional, falhas/reembolsos, concentração de benefícios e curtidas.

## Critério de avanço

Evidência de compra e entrega direta, viabilidade econômica e comercial, desenho de privacidade e pagamentos, alinhamento com Lista de Desejos v1 e aprovação humana do escopo. A venda de livros via dropshipping é iniciativa relacionada, mas distinta: aqui o produto é realizar um desejo, não vender ao leitor.
