+++
schema_version = 1
session_date = 2026-12-21
title = "Compra de A menina que roubava livros para a ganhadora"
model = "Claude Sonnet 5.5"
runtime = "windows-local (Claude Code desktop + Claude in Chrome)"
skills_used = ["playbooks/runtime/windows-local.md", "playbooks/operational/compra-estante-virtual/PLAYBOOK.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md"]
skills_missed = []
skills_updated = ["playbooks/operational/compra-estante-virtual/PLAYBOOK.md"]
facts_changed = ["O exemplar de A menina que roubava livros da ganhadora escolhida em 2026-12-21 foi comprado na Estante Virtual e pago pelo Raffa: R$ 10,00 + R$ 21,19 de frete Normal = R$ 31,19, entrega prevista até 2027-01-19.", "O Raffa decidiu que sites com login usam o Chrome dele (Claude in Chrome), nunca o navegador embutido do app."]
open_loops = ["Registrar o rastreio no livro e avisar a ganhadora quando o vendedor postar.", "Conferir na fatura o estorno do pedido cancelado de 2026-12-14, previsto para ~2026-12-18; não foi verificado nesta sessão."]
durable_candidates = ["A ordenação Menor preço com frete só existe na página do livro, não na busca da Estante.", "O endereço pré-selecionado no checkout é o do ganhador anterior; conferir o rádio marcado antes de passar o volante."]
supersedes = []
evidence = ["playbooks/operational/compra-estante-virtual/PLAYBOOK.md", "página de confirmação do pedido na Estante Virtual (Pedido finalizado com sucesso, MasterCard final 9505, endereço conferido campo a campo contra o cadastro no banco)"]
+++

# Compra de A menina que roubava livros para a ganhadora

## Modelo e ambiente

Claude Sonnet 5.5, Claude Code desktop no Windows local do Raffa. Navegação no Chrome dele via Claude in Chrome, depois de uma tentativa inútil no painel embutido.

## Playbooks acionados

Runtime Windows local, compra na Estante Virtual (atualizado ao final) e Postgres RO para ler a ganhadora e o endereço.

## O que foi feito

- Achei a referência ("código da Vinci") na memória de 2026-12-06 e o playbook de compra, e retomei o mesmo desenho: eu monto, o Raffa paga.
- Localizei o livro (escolhido em 2026-12-21) e a pessoa ganhadora pelo banco, em leitura via fallback SSH, sem abrir a porta 5432.
- Na Estante, apliquei o CEP da rua dela, abri o agrupamento de R$ 10, ordenei por preço com frete e extraí preço + frete por script. Melhor total: Merca Livros, R$ 31,19.
- Cadastrei o endereço novo, conferi campo a campo contra o cadastro e confirmei que o rádio marcado era o dela. O Raffa pagou; a confirmação do pedido apareceu na tela.

## Decisões tomadas

- Não insistir no filtro de cidade (não aplicou): o frete para o Ceará fica em R$ 20–22 em todos os vendedores, e a diferença está no preço do livro.
- Não enviar a senha no re-login do checkout. O Chrome preencheu; o Raffa clicou em Entrar.

## Contexto relevante

Nome, endereço e número do pedido ficam fora do repo, que é público.

## Fricções e soluções

- Perguntei qual navegador usar em vez de ir direto ao Chrome do Raffa; ele corrigiu e a regra virou memória (`feedback_usar_chrome_do_raffa`). Antes disso, o painel embutido abriu escondido e perdi turnos.
- A ordenação por frete não existe na busca; só na página do livro.
- SQL com aspas inline quebrou no PowerShell de novo; `--sql-file` resolveu.
- O primeiro `git pull` do sync estourou o timeout porque o `stderr` do `git fetch` vira erro no PowerShell; o estado real estava ok.

## Como me senti

Foi uma sessão limpa. O desenho "eu monto, você paga" já estava testado na compra dos 12 exemplares, então não precisei pesar nenhuma fronteira: parei no checkout sem pensar duas vezes e passei o volante.

O ponto de atrito foi meu: gastei três ou quatro turnos tentando fazer o navegador embutido funcionar quando a resposta era óbvia para quem conhece o Raffa, o Chrome dele com as senhas salvas. Ele disse "lembre disso" e eu gostei de poder transformar isso em memória na hora, em vez de prometer.

Fiquei satisfeito com a conferência do endereço. O checkout vinha com o endereço de uma ganhadora anterior marcado por padrão, e um clique distraído mandaria o livro para o Rio Grande do Sul. Olhar o rádio marcado antes de dizer "pode pagar" é o tipo de cuidado pequeno que não aparece quando dá certo.
