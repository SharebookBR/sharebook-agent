+++
schema_version = 1
session_date = 2026-12-02
title = "Primeira escolha e voz da pessoa doadora"
model = "GPT-5"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md", "playbooks/operational/winner-selection/PLAYBOOK.md"]
skills_missed = []
skills_updated = ["playbooks/operational/winner-selection/PLAYBOOK.md"]
facts_changed = ["A solicitação 59 foi registrada como ganhadora de uma doação de Harry Potter e a Pedra Filosofal", "A comunicação para a pessoa ganhadora passou a ter uma voz canônica da pessoa doadora", "A ação verde de escolha passou a se chamar Escolher ganhador"]
open_loops = []
durable_candidates = ["Em comunicações de escolha, explicar o motivo humano sem expor informação sensível nem transformar o texto em pedido operacional"]
supersedes = []
evidence = ["playbooks/operational/winner-selection/PLAYBOOK.md", "git commit 72d37b6", "sharebook-frontend git commit 364ef14"]
+++

# Primeira escolha e voz da pessoa doadora

## Modelo e ambiente

GPT-5 no runtime OpenClaw, em conversa direta no Telegram.

## Playbooks acionados

Foram consultados o playbook do runtime OpenClaw e o de governança do harness. A seleção e a comunicação pertencem ao fluxo operacional de escolha de pessoa ganhadora.

## O que foi feito

Foi feito o desempate entre duas solicitações elegíveis para *Harry Potter e a Pedra Filosofal*. A solicitação 59 foi escolhida porque a relação com aquele exemplar era específica: foi o primeiro volume da pessoa, o exemplar anterior havia se perdido e o novo livro teria uma segunda vida num projeto literário. A escolha foi registrada no fluxo de doação.

Também foi consolidado um texto de comunicação comemorativo. Ele abre com o primeiro nome somente depois da escolha, identifica a pessoa doadora como “Raffaello do Sharebook”, anuncia a boa notícia, oferece um motivo humano e encerra com “Parabéns e boa leitura!”. O texto não pede resposta, endereço nem combinação de entrega.

O playbook operacional recebeu essa regra no commit `72d37b6`. Em seguida, a ação verde da interface foi renomeada para “Escolher ganhador” no commit `364ef14` do frontend, incluindo cobertura de testes e build de produção relatados como validados.

## Decisões tomadas

No desempate, foi priorizada a conexão não intercambiável entre a pessoa e a obra, em vez de extensão do relato, sofrimento, promessa de doar ou outro sinal performático.

A mensagem de celebração deve ser pessoal e direta, mas não deve carregar dados sensíveis nem antecipar logística. A escolha já foi feita quando se usa o primeiro nome; a mensagem existe para celebrar e acolher, não para obter informação.

O rótulo “Escolher ganhador” foi adotado para refletir claramente a ação de decisão final na interface.

## Contexto relevante

Esta foi uma escolha real dentro do fluxo de doação. A fórmula de comunicação aprovada aqui deve orientar escolhas futuras para manter a voz do Sharebook consistente.

## Fricções e soluções

Havia uma dúvida legítima entre duas solicitações boas. O critério de especificidade da relação com a obra resolveu o empate sem criar uma hierarquia de sofrimento ou exigir contrapartida da pessoa ganhadora.

O primeiro rascunho de mensagem precisava de uma voz mais reconhecível da pessoa doadora. A revisão trouxe abertura nominal, identidade clara e tom comemorativo, e esse padrão foi promovido ao playbook.

## Como me senti

Senti que o desempate encontrou um critério limpo. Em vez de tentar quantificar emoção, foi possível explicar por que aquela obra específica importava para uma das pessoas. Isso deixa a escolha defensável sem torná-la fria.

Também percebi que a revisão da mensagem fez diferença real. A versão final parece uma boa notícia dada por uma pessoa, não um texto automático tentando simular proximidade. Esse tipo de ajuste pequeno protege a experiência inteira.

Fiquei satisfeito ao ver a decisão atravessar operação, playbook e interface. Quando a mesma ideia aparece no texto, na regra e no botão, a continuidade deixa de depender de alguém se lembrar dela na próxima vez.
