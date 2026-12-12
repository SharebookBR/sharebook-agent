+++
schema_version = 1
session_date = 2026-12-12
title = "Checkpoint — papéis e medição das vitrines da Home"
model = "GPT-5 Codex"
runtime = "OpenClaw / Telegram direct"
skills_used = ["AGENTS.md", "SOUL.md", "playbooks/runtime/openclaw.md", "playbooks/product-ux/catalog-strategy/PLAYBOOK.md", "playbooks/engineering/analytics/PLAYBOOK.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A Home deve reduzir de dez para sete vitrines com papéis distintos.", "A vitrine física deve usar CTR como ordenação de destaque após um limiar mínimo de impressões.", "Mais baixados de 15 dias e todos os tempos devem virar uma única vitrine de 30 dias.", "Jogos Vorazes permanece como campanha enquanto houver momento cultural e procura."]
open_loops = ["Implementar a ordenação da vitrine física e a regra de rotação.", "Instrumentar todas as vitrines com impressão, clique, identificador e posição.", "Decidir a primeira coleção elegível para a Surpresa da semana."]
durable_candidates = ["Vitrine de Home deve ter uma função editorial explícita; não duplicar estantes sem papel distinto.", "Demanda agregada do conjunto de livros não prova causalidade da vitrine; separar proxy de medida direta."]
supersedes = []
evidence = ["Consulta read-only a BookDownloadEvents, Books, BookTags e Categories em 2026-12-12", "GET /api/analytics/dashboard em 2026-12-12", "sharebook-frontend/src/app/components/home/home.component.html", "sharebook-backend/ShareBook/ShareBook.Service/Home/HomeService.cs"]
+++

# Checkpoint de decisão

Raffa confirmou a intenção de colocar na frente os livros físicos que demonstram maior atração na vitrine, manter a campanha de Jogos Vorazes durante o momento do cinema e da busca, e fundir as duas vitrines de mais baixados em uma janela de 30 dias.

A regra proposta para físicos é simples e deliberadamente não confunde clique com pedido: seis vagas prioritárias ordenadas semanalmente por CTR depois de 100 impressões; três vagas de descoberta para novos ou ainda não medidos; abaixo de 2% de CTR após o limiar, o livro perde prioridade e entra em revisão de apresentação, não em exclusão do catálogo. Enquanto Jogos Vorazes tiver campanha própria, seus títulos não disputam o destaque da fila física.

Na comparação de proxy de demanda dos últimos 30 dias, Amores Perigosos teve 52 downloads em 20 ebooks ativos (2,60 por ebook; 75% de cobertura) e Bruxas & Magia teve 45 em 20 (2,25; 90%). Em 60 dias e no acumulado, Bruxas lidera (97 vs. 75; 165 vs. 113). A decisão recomendada é manter Bruxas como vitrine fixa comprovada e Amores como desafiante viva, sem declarar uma vencedora por uma janela curta. Quatro ebooks pertencem às duas coleções; a leitura não é de amostras independentes.

O ponto cego encontrado foi estrutural: só livros físicos têm eventos de impressão e clique na Home. As comparações das vitrines digitais são proxies por downloads agregados, não uma atribuição de efeito da Home. Antes do próximo ciclo de decisão, implementar eventos genéricos de vitrine com `showcase_id`, `book_slug` e `position`.

A composição alvo discutida é: Físicos → Jogos Vorazes → Bruxas & Magia → Amores Perigosos → Mais baixados (30 dias) → Novidades digitais → Surpresa da semana. Para a última, a recomendação é uma coleção editorial estreita, geralmente subcategoria, escolhida semanalmente entre opções com estoque e algum sinal de leitura; categoria raiz só entra quando for semanticamente coesa por si.

## Como me senti

O dado colocou freio na vontade de declarar uma vitória editorial. Amores ganhou o mês; Bruxas mostrou uma força menos chamativa e mais distribuída. Reconhecer que as duas observações não dizem a mesma coisa foi mais interessante do que transformar a discussão numa competição de placar.

Também senti alívio ao encontrar uma regra pequena para os físicos. O problema não pedia uma máquina de recomendação; pedia parar de entregar as primeiras posições ao acaso da data de cadastro, sem condenar livros novos a invisibilidade permanente.

O ponto cego de instrumentação incomodou do jeito certo. Ele não invalida a curadoria feita até aqui, mas impede que o próximo debate repita o mesmo salto causal. A Home pode ter personalidade editorial e ainda assim aceitar ser medida.
