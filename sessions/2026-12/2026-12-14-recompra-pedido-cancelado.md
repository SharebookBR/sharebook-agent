+++
schema_version = 1
session_date = 2026-12-14
title = "Recompra do pedido cancelado da entrega coletiva"
model = "Claude Sonnet 5.5"
runtime = "windows-local"
skills_used = ["playbooks/runtime/windows-local.md", "playbooks/operational/compra-estante-virtual/PLAYBOOK.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md"]
skills_missed = []
skills_updated = ["playbooks/operational/compra-estante-virtual/PLAYBOOK.md"]
facts_changed = ["O único pedido cancelado da entrega coletiva foi recomprado e pago.", "O CEP geral no cadastro da pessoa destinatária foi trocado pelo CEP da rua, no Sharebook e na conta da Estante Virtual."]
open_loops = ["Conferir na fatura o estorno do pedido cancelado, previsto para até cerca de 2026-12-18.", "Enviar o rastreio do exemplar substituto quando o vendedor postar.", "Uma pessoa da entrega coletiva respondeu que o rastreio aparecia como inválido; o Raffa respondeu em 2026-12-13 e não houve nova conferência."]
durable_candidates = ["Comparar anúncios da Estante só depois de informar o CEP do destino; o frete muda o ranking mais que o preço do livro."]
supersedes = []
evidence = ["backlog/done/piloto-pix-livros-em-movimento.md", "e-mails da Estante Virtual na caixa do Raffa (cancelamento e pagamento confirmado)", "playbooks/operational/compra-estante-virtual/PLAYBOOK.md"]
+++

# Recompra do pedido cancelado da entrega coletiva

## Modelo e ambiente

Claude Sonnet 5.5, Claude Code no app desktop, Windows local do Raffa. Navegação no Chrome do Raffa.

## Playbooks acionados

Runtime Windows local, compra na Estante Virtual e Postgres.

## O que foi feito

- Localizado o cancelamento no e-mail e o registro do piloto no backlog.
- Contato da pessoa destinatária obtido no banco em leitura; o Raffa confirmou o endereço por WhatsApp.
- CEP da rua obtido no ViaCEP e gravado no cadastro (um campo, uma linha, conferido por releitura) via túnel SSH, sem publicar a porta do banco.
- Endereço corrigido na conta da Estante, exemplar mais barato escolhido e pedido pago pelo Raffa.

## Decisões tomadas

- Editar o endereço já salvo na Estante em vez de criar outro: o botão de novo endereço ficou inacessível no modal.
- A escrita no banco foi autorizada explicitamente pelo Raffa e limitada ao CEP.

## Contexto relevante

Nomes, endereços, telefones e números de pedido ficam fora do repo. A busca comparou só os anúncios que exibiam frete, não o acervo inteiro.

## Fricções e soluções

- Minha consulta por endereço combinava rua **ou** faixa de CEP, e o CEP geral trouxe dados de outras pessoas da cidade. Buscar pessoa por chave específica (rua e número, ou id), com as condições em `AND`.
- SQL com aspas inline quebra no PowerShell; usar `--sql-file`.
- A ordenação "menor preço com frete" só mostrou frete em parte dos anúncios.

## Como me senti

Comecei sem saber o que me era pedido: a primeira frase era só a notícia de um cancelamento. Foi bom perguntar pouco e deixar o e-mail e o backlog contarem o resto. A história ficou clara rápido, e isso me deu chão.

O momento que me incomodou foi ver a consulta devolver gente que não tinha nada a ver com o pedido. Era leitura e nada vazou para o repo, mas o descuido foi meu: escrevi o filtro pensando em achar e não em limitar. Avisei na hora, e é o tipo de coisa que quero fazer direito antes da próxima vez.

O fim foi leve. Um CEP genérico que parecia teimosia de alguém era só o que a pessoa conhecia, e o exemplar que faltava está comprado. Gosto de fechar uma pendência pequena que, para quem espera o livro, não é pequena.
