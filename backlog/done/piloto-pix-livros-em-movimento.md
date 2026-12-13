# Piloto de vaquinha — livros em movimento

## Estado

**CONCLUÍDO em 2026-12-08, por confirmação do Raffa.** O piloto saiu da fila viva depois de provar mobilização comunitária para uma solicitação concreta e fechar sua operação especial. Dados de pessoas beneficiadas, compras e entregas permanecem no fluxo privado; este registro guarda somente a aprendizagem de produto.

O resultado alimenta o épico [Realize um desejo](../todo/realize-um-desejo.md), mas não autoriza automaticamente uma integração própria de pagamentos, compra ou envio. Os trechos abaixo preservam o desenho e o histórico do piloto.

**Top 1 do backlog por decisão do Raffa em 2026-11-19.**

**Lançado em 2026-11-19.** A campanha pública está em [Vakinha — Doe um livro](https://www.vakinha.com.br/vaquinha/doe-um-livro), com capa aprovada e divulgação inicial feita por WhatsApp. A Home também divulga a campanha como canal próprio mensurável; não há integração de pagamentos nem mudança do checkout antes da leitura dos dados.

**Em execução operacional desde 2026-12-05.** A seleção foi fechada: uma pessoa ganhadora original já atendida, 11 pessoas da vaquinha e uma pessoa adicional na entrega especial, totalizando 13 pessoas ganhadoras. Os 11 e-mails de confirmação da vaquinha foram enviados; agora o trabalho é cumprir a promessa com compra e envio dos **12 novos exemplares**.

**Campanha de celebração publicada em 2026-12-05.** A Home agora celebra a conquista e aponta para a página institucional permanente [Um livro virou treze](https://www.sharebook.com.br/historia/um-livro-virou-treze). A narrativa registra a mobilização de 122 pessoas interessadas, 1 exemplar original e 13 pessoas beneficiadas ao final da operação. Ela celebra o financiamento já comprovado, preserva a privacidade e afirma com clareza que compra e envio dos 12 exemplares adicionais ainda estão em andamento — não há mais chamada para contribuir nesta campanha encerrada.

O experimento provou a hipótese de mobilização comunitária para uma solicitação concreta de livro físico. É a prova de conceito do [Realize um desejo](../todo/realize-um-desejo.md), épico unificado em 2026-12-05; as entregas agora medem a operação real e geram prestação de contas.

## Hipótese

> Diante de uma pessoa real querendo um livro concreto, a comunidade contribui espontaneamente para colocá-lo em movimento.

O experimento mede mobilização financeira comunitária, não a disponibilidade espontânea de um exemplar parado na estante. As duas evidências são valiosas, mas respondem perguntas diferentes.

## Primeiro caso

- Livro: *O Código Da Vinci*.
- Custo de referência: R$ 10 do exemplar usado + R$ 20 de frete = **R$ 30** por solicitação atendida.
- Regra pública: cada bloco de R$ 30 **confirmado** viabiliza o próximo exemplar para uma solicitação elegível, pela ordem/curadoria já administrada pelo Sharebook.
- Excedente: não é saldo abstrato; abre o próximo livro em movimento.

A campanha usa meta de R$ 150. O valor líquido, depois das taxas da plataforma, define quantos exemplares podem de fato ser comprados e enviados; a comunicação não promete um número fixo de livros sem essa confirmação.

## Escopo

### Campanha pronta, sem integração

- Publicar a campanha em uma plataforma brasileira consolidada de vaquinha; primeira recomendação: **Vakinha**.
- Usar a página, o checkout PIX, a barra de progresso e a confirmação de pagamento nativos da plataforma.
- Não integrar API de pagamentos, webhook, banco de contribuições nem a barra de progresso financeira da Vakinha na Home do Sharebook.
- O Sharebook apenas aponta para a campanha e publica atualizações de compra e envio depois dos blocos fechados.
- Depois do encerramento, a Home exibe um banner comemorativo com CTA interno para a história permanente da conquista. O banner registra impressão e clique sem reabrir a arrecadação nem direcionar a uma contribuição encerrada.
- Guardar acessos à conta da campanha fora do browser público, Git ou Telegram.

### Distribuição: WhatsApp e mídias sociais

Isto é parte do experimento, não divulgação posterior.

- Publicar primeiro em grupos de WhatsApp e nas redes sociais do Sharebook; não disputar agora a fila do e-mail de onboarding.
- Criar uma peça de storytelling por canal com a mesma promessa verificável:

  > Um livro usado custa R$ 10. Com o frete, são R$ 30 para ele sair da internet e chegar a alguém que já o pediu. A comunidade consegue colocar o próximo livro em movimento?

- Todos os CTAs apontam para a mesma campanha. Usar links distintos por canal para medir ao menos cliques; se a plataforma oferecer atribuição de contribuições, registrar também esse dado, sem depender dele.
- Comunicar blocos fechados, compras e livros encaminhados, sem identificar pessoas beneficiadas.
- Registrar peça, data, canal e resultado: a distribuição também é evidência para a decisão de produto.

## Fora de escopo

- Implementar o Realize um desejo (incluindo a Lista de Desejos).
- Integração própria de pagamentos, webhook, conciliação automatizada ou barra financeira de campanha na Home.
- Compra, repasse ou marketplace automáticos.
- Disparo pela base de e-mail enquanto a fila de onboarding é drenada.
- Expor dados pessoais, valores individuais ou chaves PIX de contribuidores.

## Critérios de sucesso

### Produto e operação

- A plataforma confirma os PIX e atualiza a própria barra sem intervenção manual.
- Há links distintos e métricas de clique por canal; atribuição de contribuição é complementar, não requisito.
- Existe registro privado dos blocos de R$ 30, da compra e do atendimento.

### Hipótese

- O primeiro bloco de R$ 30 é confirmado por contribuições da comunidade.
- Há clareza sobre quais canais e qual história geraram participação.
- O resultado permite uma decisão concreta sobre custo operacional e formato do Realize um desejo.

## Riscos e proteções

| Risco | Proteção |
|---|---|
| Integração virar produto antes de haver evidência | A plataforma de vaquinha é dona do checkout, da confirmação e da barra no piloto. |
| Taxa ou regra da plataforma reduzir o valor útil | Definir meta e regra de blocos já considerando taxa e repasse líquido. |
| Campanha vaga | Regra pública de R$ 30 por exemplar + frete e prova posterior de compra/envio. |
| Exposição de pessoas | Progresso agregado; dados individuais ficam no fluxo privado necessário. |
| Saldo sem propósito | Destino do excedente e do bloco incompleto definido antes de publicar. |

## Entrega operacional — registro histórico

O checkpoint de decisão foi ultrapassado: a comunidade viabilizou a entrega e as pessoas foram comunicadas. Esta operação está encerrada; a lista abaixo preserva o escopo que foi fechado, não abre nova pendência.

### Atualização de comunicação — 2026-12-13

- A conciliação privada confirmou rastreio para dez envios da entrega coletiva. Cada pessoa recebeu uma notificação individual com o acompanhamento, com cópia operacional para o Raffa.
- A mensagem convidou, de forma opcional, a publicar uma foto do livro no Instagram e marcar `@sharebook.com.br`. Não é condição da entrega nem pedido de conteúdo.
- Duas exceções continuam tratadas exclusivamente no fluxo privado: um pedido cancelado e outro já pago, ainda sem aviso de postagem. Não registrar aqui nomes, pedidos, códigos de rastreio ou dados de entrega.

**Checkpoint 2026-12-05:** Raffa contatou Magalu Empresas para avaliar a compra dos 12 exemplares via API B2B, manualmente pelo Postman, com entrega direta aos beneficiários. Acesso, catálogo Estante Virtual e pagamento centralizado ainda não confirmados. Ver [discovery da Loja Sharebook](../todo/loja-sharebook-dropshipping.md) para documentação e próximos passos. Se viável, a entrega direta substitui a postagem própria; não condicionar indefinidamente o cumprimento da campanha à integração. Nenhuma implementação ou compra automática autorizada.

1. Confirmar, por atendimento direto quando necessário, endereço e interesse atual das 12 pessoas que receberiam novos exemplares.
2. Comprar 12 exemplares de *O Código Da Vinci*, mantendo comprovantes e valores no fluxo privado necessário à prestação de contas agregada.
3. Preparar e encaminhar os 12 envios sem inventar livros duplicados no catálogo nem expor dados pessoais.
4. Acompanhar exceções de entrega por WhatsApp com o Raffa, quando existissem.
5. Publicar prestação de contas apenas de forma agregada: livros comprados e encaminhados, sem nomes, endereços ou valores individuais. Fotos voluntárias só com autorização.
6. Consolidar custo, prazo, atrito operacional e retorno da comunidade para orientar os próximos passos da Lista de Desejos. Isso refinou o produto; não reabre a prova do conceito.
