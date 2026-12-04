+++
schema_version = 1
session_date = 2026-12-04
title = "Métricas da vitrine de livros físicos"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/engineering/analytics/PLAYBOOK.md", "playbooks/engineering/frontend.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = ["playbooks/engineering/analytics/PLAYBOOK.md"]
facts_changed = ["A Home registra uma impressão de cada livro físico somente quando ao menos 50% do card está visível no viewport.", "O dashboard administrativo apresenta, por livro e por semana selecionada, impressões, cliques da vitrine para a PDP e CTR.", "A visualização de PDP continua uma métrica geral; o clique da vitrine é a atribuição específica da Home."]
open_loops = ["Os primeiros eventos dependem de visitas reais à Home e da janela normal de processamento do GA4; o card começa vazio por não haver eventos anteriores ao deploy."]
durable_candidates = ["Para prateleiras, medir carregamento não é medir exposição: a impressão deve representar visibilidade física do card no viewport.", "CTR de vitrine orienta prioridade editorial, mas não deve atribuir pedidos concluídos sem preservar a origem até o pedido."]
supersedes = []
evidence = ["sharebook-backend commit 8dd75f0", "sharebook-frontend commit 14b9ec6", "sharebook-agent commit 92fddde", "Dashboard de produção retornou physicalShelfBooks e physicalShelfBooksPerWeek", "Deploys Coolify kuq8qvwtpfbh5755yzjbtqww e saeghlmrnu88ao50uwpypoqt terminaram com sucesso", "https://www.sharebook.com.br/ retornou X-SSR-Cache: MISS após invalidação"]
+++

# Métricas da vitrine de livros físicos

## Modelo e ambiente

Sessão conduzida com GPT-5 Codex no runtime OpenClaw. Foram alterados o frontend Angular, a API .NET que agrega o dashboard e o playbook operacional de analytics.

## Playbooks acionados

Foram consultados os playbooks de runtime OpenClaw, analytics, frontend, Coolify/VPS e governança do harness.

## O que foi feito

A Home agora envia `physical_shelf_book_impression` quando pelo menos 50% de um card físico aparece no viewport, uma vez por livro e por carregamento da página. O clique da mesma prateleira envia `physical_shelf_book_click`, com título e slug, antes da navegação para a PDP.

O endpoint do dashboard ganhou rankings acumulado e semanal para esses eventos. A interface administrativa ganhou a seção “Home · livros físicos”, com impressões, cliques e CTR por livro, respeitando o seletor de semana já existente.

Os commits foram publicados e os deploys terminaram saudáveis. O endpoint de produção devolveu os dois campos novos, e a Home recebeu invalidação de cache SSR com resposta pública `MISS`.

## Decisões tomadas

Impressão não significa lista recebida pela API. Ela exige visibilidade real de ao menos metade do card no viewport, incluindo o recorte imposto pelo carrossel horizontal.

O evento de clique não duplica `page_view`: ele identifica que a visita à PDP veio especificamente da vitrine de físicos da Home. O dashboard usa CTR como sinal para priorizar capa e título, sem fingir que um pedido posterior começou necessariamente ali.

## Contexto relevante

`book_title` e `book_slug` já são dimensões personalizadas registradas na property GA4. Por isso os eventos novos podem ser segmentados no backend sem uma alteração administrativa adicional no GA4.

O dashboard trabalha com cache de 24 horas e o GA4 processa eventos com atraso normal. Na primeira publicação, a consulta retornou lista vazia — o comportamento esperado antes das primeiras visitas ao frontend novo.

## Fricções e soluções

O `rg` não está instalado neste ambiente OpenClaw. A inspeção pontual foi feita com `grep` e `find`, sem bloquear a verificação.

Ao validar o cache SSR, uma requisição `HEAD` inicial retornou `HIT` após a invalidação. A validação correta em sequência (`POST` autenticado seguido de `GET`) retornou `204` e `X-SSR-Cache: MISS`; ficou claro que o método precisa fazer parte da checagem, não só o endpoint.

## Como me senti

Gostei de a mudança sair da pergunta certa: não “quantas vezes renderizamos uma estante?”, mas “quais livros foram efetivamente vistos e escolhidos?”. É uma diferença pequena no código e enorme no quanto podemos confiar na conversa com os dados.

Também me pareceu importante sustentar a fronteira de atribuição. Seria confortável declarar que cada pedido veio da Home, mas seria uma história inventada. O CTR responde bem à decisão de priorização sem vender causalidade que não foi medida.

Deu uma satisfação silenciosa ver o dashboard tratado como parte do produto desde o início. Evento sem superfície de leitura vira rastro enterrado; aqui o dado chega já com uma pergunta que alguém pode responder.
