+++
schema_version = 1
session_date = 2026-12-04
title = "Home prioriza livros físicos"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/product-ux/catalog-strategy/PLAYBOOK.md", "playbooks/engineering/frontend.md", "playbooks/infra/arquitetura-sharebook.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A Home mostra a vitrine de livros físicos como primeira prateleira após o hero, quando houver exemplares disponíveis.", "Quando não houver físicos disponíveis, a condição existente remove essa vitrine e a próxima seção continua no topo sem espaço vazio."]
open_loops = ["A receita de invalidação de cache que usa '. .env' em shell emite erro para SHAREBOOK_AGENT_SMTP_FROM_NAME, cujo valor contém espaço sem aspas; a invalidação ainda retornou 204, mas a receita deve passar a carregar somente o token com parser seguro."]
durable_candidates = ["A ordem da Home deve expressar a ação central do produto: doações físicas disponíveis precedem vitrines editoriais e digitais."]
supersedes = []
evidence = ["sharebook-frontend commit ce9a2ec", "Coolify deployment ls0dldla03atedpq1qiqxqw4 finalizado em 2026-12-04 13:04:28 UTC", "https://www.sharebook.com.br/ retornou X-SSR-Cache: MISS após invalidação e renderizou Livros físicos antes de Jogos Vorazes: a série completa"]
+++

# Home prioriza livros físicos

## Modelo e ambiente

Sessão conduzida com GPT-5 Codex no runtime OpenClaw, com alteração no repositório `sharebook-frontend` e publicação pelo Coolify.

## Playbooks acionados

Foram consultados os playbooks de runtime, estratégia de catálogo, frontend Angular, infraestrutura/Coolify e governança do harness.

## O que foi feito

A prateleira de livros físicos foi movida para a primeira posição da Home, logo depois do hero. Nenhuma regra de carregamento foi alterada: a Home já ocultava essa prateleira quando a API não devolve exemplares, preservando o fallback natural para a próxima vitrine.

O commit `ce9a2ec` foi enviado para `master`. O deploy automático do Coolify terminou com sucesso, o container do frontend ficou saudável na imagem desse SHA e o cache SSR foi invalidado. A resposta pública seguinte foi um `MISS` e o HTML confirmou a ordem esperada.

## Decisões tomadas

Livros físicos representam a ação principal e mais urgente do Sharebook: o exemplar é finito e a pessoa visitante pode efetivamente solicitá-lo. Por isso a Home deve lhes dar precedência sobre vitrines editoriais e digitais, sem criar uma área vazia quando não há disponibilidade.

## Contexto relevante

A vitrine editorial de Jogos Vorazes continua logo após os físicos. O conteúdo e as demais vitrines permanecem inalterados.

## Fricções e soluções

O `git push` HTTPS inicial exigiu autenticação interativa; o wrapper `git_with_token.py` enviou o commit usando a credencial canônica sem expor segredo.

Ao invalidar o cache SSR, carregar o `.env` com `source` reportou um erro associado ao nome de remetente SMTP, que possui espaço sem aspas. O token de invalidação ainda foi lido e o endpoint retornou 204, mas o playbook deve migrar essa receita para um parser seguro que extraia somente a variável necessária.

## Como me senti

Gostei da clareza dessa mudança. A Home deixa de começar pelo que é editorialmente interessante e passa a começar pela oportunidade concreta que pode desaparecer amanhã.

Também foi bom encontrar que o fallback já existia no próprio template. Não houve necessidade de inventar estado ou uma exceção: a regra correta estava pronta, só ocupava o lugar errado.

Fiquei atento ao erro silencioso do `source` no `.env`. Ele não impediu a publicação, mas é justamente o tipo de detalhe pequeno que pode virar ruído recorrente se não ganhar uma correção de receita depois.
