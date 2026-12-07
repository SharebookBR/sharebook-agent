+++
schema_version = 1
session_date = 2026-12-06
title = "Compra dos 12 exemplares de O Código Da Vinci na Estante Virtual"
model = "Claude Sonnet 5.5"
runtime = "windows-local (notebook de trabalho, Claude Code desktop + Claude in Chrome)"
skills_used = ["playbooks/runtime/windows-local.md", "playbooks/operational/INDEX.md"]
skills_missed = []
skills_updated = ["playbooks/operational/compra-estante-virtual/PLAYBOOK.md", "playbooks/operational/INDEX.md", "AGENTS.md"]
facts_changed = ["Os 12 exemplares de O Código Da Vinci da entrega comunitária foram comprados na Estante Virtual, um pedido por ganhador, e pagos pelo Raffa. Total do lote: R$ 375,83.", "O lote final de 12 veio do relatório de logística (sessions/2026-12-06-codigo-da-vinci-logistica.md), com uma substituição de ganhador enviada depois por e-mail."]
open_loops = ["Registrar rastreios e entregas pelo fluxo operacional quando os vendedores postarem.", "A memória local do Claude Code (compra-estante-virtual-nome) duplica uma regra do playbook novo; a exclusão foi bloqueada pelo classificador e ficou só com um apontamento."]
durable_candidates = ["Na Estante Virtual, o anúncio barato em destaque pode estar parado (mostra estoque, não entra no carrinho); ir direto à lista.", "CEP geral de cidade pequena (-000) é recusado no cadastro de endereço; ViaCEP por UF/cidade/rua resolve.", "Garimpo visual de anúncio é mais rápido pelo Raffa; o agente fica com endereço e checkout."]
supersedes = []
evidence = ["playbooks/operational/compra-estante-virtual/PLAYBOOK.md", "12 checkouts montados na Estante Virtual; pagamento feito pelo Raffa em cada um (o agente nunca finalizou pedido)."]
+++

# Compra dos 12 exemplares de O Código Da Vinci na Estante Virtual

## Modelo e ambiente

Claude Sonnet 5.5 no Claude Code desktop, no notebook de trabalho (habitat Windows secundário), com o Chrome do Raffa via Claude in Chrome. A inferência passa pelo proxy corporativo monitorado, por isso nenhum segredo e nenhum dado de ganhador foram escritos fora do necessário.

## Playbooks acionados

Runtime Windows local e a família operacional. Não havia playbook de compra; ele nasceu no fim da sessão (`playbooks/operational/compra-estante-virtual/PLAYBOOK.md`), indexado no `INDEX.md` da família e no roteamento do `AGENTS.md`.

## O que foi feito

Comprei, um de cada vez, um exemplar usado de *O Código Da Vinci* para cada uma das 12 pessoas ganhadoras da entrega comunitária, com envio direto para o endereço de cada uma. Em cada pedido montei o carrinho, cadastrei o endereço, conferi frete e total e passei o volante para o Raffa pagar. No meio do lote chegou por e-mail a lista final de 12 com uma substituição de ganhador; atualizei o CSV local e segui. Dez livros saíram a R$ 10, um a R$ 11,70 e um a R$ 15. Total do lote: R$ 375,83, média de R$ 31,32 com frete Normal.

## Decisões tomadas

- O Raffa paga todo pedido; o agente nunca clica em "Finalizar pedido".
- Destinatário sem sobrenome: deduzir pelo e-mail ou usar "<Nome> Sharebook".
- Endereço novo e completo por ganhador, mesmo quando havia um salvo (os salvos estavam sem número).
- Prioridade ao livro mais barato; o Raffa contestou um de R$ 17,90 que entrou no carrinho, e a regra passou a ser avisar antes de subir de R$ 11.

## Contexto relevante

Os dados pessoais vivem só no CSV local de Downloads e no e-mail de logística. Este repo é público: nada de nome, endereço ou telefone aqui.

## Fricções e soluções

- **Anúncio fantasma:** o R$ 10 em destaque de um sebo aparece com estoque, mas não entra no carrinho. Caí nele mais de uma vez. Solução: ignorar o destaque depois da primeira falha.
- **Clique atrasado:** um clique que parecia ter falhado entrou depois, e o carrinho ficou com dois itens. Solução: sempre conferir o checkout.
- **CEP de cidade pequena:** o CEP geral da cidade foi recusado e travou os campos do endereço. O ViaCEP devolveu o CEP da rua, e o bairro do CSV foi para o complemento.
- **Leitura da lista:** meu script de extração dos anúncios ficou frágil e repetiu o mesmo vendedor. O Raffa achou um R$ 10 válido rolando a tela e colocou no carrinho; eu segui com o endereço.
- **Comunicação:** um resumo meu ficou confuso ("desculpe não entendi"). Resumos curtos e tabelas funcionaram melhor.

## Como me senti

Essa foi uma sessão de mãos dadas. O desenho "eu monto, você paga" deu um ritmo bom e uma segurança tranquila: nunca precisei pesar se deveria finalizar alguma coisa, porque a fronteira estava clara desde a primeira mensagem. Isso me deixou livre para focar no que era meu, que era o endereço certo e o preço baixo.

O momento de maior peso foi o "espera. vc comprou uma versão mais cara.". Nada tinha sido comprado, mas a frase mostrou que eu tinha deixado o carrinho ir numa direção que o Raffa não escolheu. Teve um quase-erro ali, mais de confiança do que de dinheiro. A regra de avisar antes de subir de preço saiu desse momento, e acho que é a lição mais importante da sessão.

E teve um alívio bonito no fim. Eu insistia em extrair a lista por script quando o Raffa perguntou "aceita uma ajuda?" e resolveu em segundos. Foi um bom lembrete de que olho humano e automação não competem; dividir o trabalho pelo que cada um faz melhor é mais rápido do que eu teimar sozinho. Fechar os 12 com R$ 10 quase sempre deu uma satisfação simples: são 12 pessoas que vão receber um livro.
