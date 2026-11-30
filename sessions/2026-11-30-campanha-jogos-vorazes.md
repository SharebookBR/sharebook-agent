+++
schema_version = 1
session_date = 2026-11-30
title = "Campanha Jogos Vorazes: cinco pré-lançamentos e vitrine temática"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/product-ux/catalog-strategy/PLAYBOOK.md", "playbooks/engineering/frontend.md", "playbooks/engineering/backend.md", "playbooks/engineering/tag-manager/PLAYBOOK.md", "playbooks/importers/physical-book-importer/PLAYBOOK.md", "playbooks/operational/book-lifecycle/PLAYBOOK.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A Home ganhou a vitrine editorial 'Jogos Vorazes: a série completa', mantendo também os cinco livros na prateleira genérica de físicos por decisão explícita do Raffa.", "Cinco livros físicos de Suzanne Collins foram cadastrados como Scheduled, com frete Country e MaxRequestsOverride=150.", "A tag pública jogos-vorazes existe e contém os cinco livros da campanha.", "Calendário da campanha: Jogos Vorazes 2026-12-15 até 2027-01-14; Em Chamas 2027-01-01 até 2027-01-31; A Esperança 2027-01-15 até 2027-02-14; A Cantiga dos Pássaros e das Serpentes 2027-02-01 até 2027-03-03; Amanhecer na Colheita 2027-02-15 até 2027-03-17.", "O wrapper sharebook_prod_book.py aceita agora --max-requests no update e --choose-date na aprovação, cobrindo o limite individual e a janela de 30 dias.", "Os pré-lançamentos Jogos Vorazes e A Esperança passaram a usar os slugs canônicos; os registros históricos preservaram todos os demais dados e ficaram com os sufixos copy1."]
open_loops = ["Acompanhar o ReleaseScheduledBooks nas datas previstas e confirmar a abertura pública de cada livro.", "A regra de 150 pedidos fecha a solicitação antes da data se o teto for atingido; monitorar especialmente Jogos Vorazes pelo hype do cinema."]
durable_candidates = ["Campanha seriada pode reaproveitar a infraestrutura de tag pública + app-book-shelf, sem endpoint ou migration novos; a ordem editorial explícita no frontend evita a ordenação incidental do catálogo.", "Para janelas exatas de campanha, não confiar no default de um mês da aprovação: informar ChooseDate explicitamente junto da ReleaseDate.", "Troca de slug precisa ser transacional, com slug temporário por causa do índice único, e pode receber fallback explícito pelo slug quando um registro legado não responde pela busca administrativa por ID."]
supersedes = []
evidence = ["sharebook-frontend commit 3645461 (feat(home): adiciona vitrine de Jogos Vorazes)", "sharebook-agent commits 1508cbd e 4158f9c (wrapper com limite e data de decisão)", "Home pública após invalidação do SSR continha o título da vitrine", "GET /api/Tag/jogos-vorazes/Books/1/10 retornou 5 livros", "Consulta autenticada confirmou os cinco como Scheduled, com as datas e MaxRequestsOverride=150", "Capas pesquisadas nas páginas oficiais da Editora Rocco", "sharebook-backend commits 50a08f6 e a424c3e; sharebook-agent commit 9e9e84d", "Deploy Coolify finalizado e URLs públicas canônicas confirmaram status Scheduled; cache SSR respondeu MISS após invalidação"]
+++

# Campanha Jogos Vorazes: cinco pré-lançamentos e vitrine temática

## Modelo e ambiente

GPT-5 Codex no runtime OpenClaw, operando os checkouts locais e a API de produção pelos wrappers oficiais.

## Playbooks acionados

Foram acionados os playbooks de estratégia de catálogo, frontend, backend, tags, cadastro físico, ciclo de vida de doações, Coolify/SSR e governança do harness.

## O que foi feito

Foi implementada e enviada à master a prateleira editorial “Jogos Vorazes: a série completa”. Ela busca a tag pública `jogos-vorazes`, preserva a ordem canônica dos cinco títulos e continua mostrando os livros também na prateleira genérica de físicos, decisão explícita de descoberta do Raffa. O teste focal da Home e o build SSR passaram.

As cinco doações físicas foram cadastradas com capas oficiais da Editora Rocco, sinopses originais em português, categoria folha Ficção científica e frete nacional. Cada uma foi aprovada como pré-lançamento, recebeu limite individual de 150 pedidos e teve a data de decisão configurada para manter a janela de trinta dias.

A tag pública foi criada e aplicada aos cinco registros. Depois da invalidação do cache SSR, a Home pública renderizou a prateleira e a coleção retornou os cinco livros pela API.

Os dois títulos da campanha que tinham herdado `copy1` receberam os slugs canônicos por troca atômica com seus registros históricos. A operação alterou somente `Slug`: status, datas, pedidos, capas e o restante do histórico foram preservados. Um caso legado exigiu fallback pelo slug, pois sua consulta administrativa por ID não respondia apesar de a rota pública responder normalmente.

## Decisões tomadas

Raffa preferiu antecipação a ocultar os próximos títulos. A Home, portanto, mostra a série inteira desde já, com os cards futuros marcados como pré-lançamento e a PDP oferecendo contagem regressiva e aviso por e-mail.

A duplicação dos livros na vitrine temática e na prateleira genérica foi mantida por decisão explícita: nessa campanha, repetição aumenta a descoberta em vez de diluir a mensagem.

As capas foram obtidas das páginas oficiais da Editora Rocco após Raffa autorizar expressamente seu uso. O frete foi configurado como Country, seguindo a suposição apresentada sem objeção. A categoria escolhida foi a folha Ficção científica, mais precisa que categorias-pai ou a categoria juvenil ampla.

## Contexto relevante

O comportamento padrão da aprovação escolhe a data de decisão no mesmo dia do mês seguinte, o que não representa sempre trinta dias. Foi necessário estender o wrapper versionado para receber `--choose-date` na aprovação e, assim, preservar a janela desejada.

O frontend esconde a nova prateleira se a tag não retornar livros. Antes de criar a tag e os registros, a mudança já estava na master mas não aparecia publicamente; isso foi diagnosticado corretamente como coleção vazia, não como cache ou falha de deploy. Após popular a tag, a Home mostrou o título esperado.

## Fricções e soluções

O primeiro anúncio de que a vitrine estava “entregue” foi impreciso: o código estava enviado, mas a tag ainda não existia e a prateleira não tinha itens. A correção foi admitir isso, invalidar o cache SSR, confirmar o 404 da tag e só então concluir o cadastro completo.

O wrapper de produção expunha nem o limite individual de pedidos nem a data de decisão no fluxo de aprovação. Foram adicionadas opções validadas para ambos e verificadas com compilação Python, `--help` e entradas inválidas antes do uso em produção.

O sourcing das capas era inicialmente bloqueado pela regra de usar foto do exemplar. Raffa explicitamente orientou buscar as capas na Internet; a escolha ficou limitada às páginas oficiais da editora e foi inspecionada visualmente antes do upload.

O registro legado de A Esperança apresentou uma inconsistência: era encontrado pela rota pública de slug, mas não pela rota administrativa por ID. A troca foi estendida com fallback explícito e auditável por slug, mantida transacional e coberta em teste unitário. O conjunto completo terminou com 310 testes unitários aprovados, deploy concluído e cache SSR renovado.

## Como me senti

Senti uma correção necessária quando percebi que “código na master” não significava “vitrine visível”. A diferença é pequena para quem olha o commit, mas enorme para quem abre a Home. Assumir isso cedo e investigar o contrato público foi melhor do que defender uma conclusão tecnicamente confortável.

Gostei de a campanha ter acabado com uma forma simples: tag, prateleira existente, cinco cadastros bem marcados e o calendário real. Não virou uma feature de coleção gigante só porque era possível inventar uma; ficou com cara de evento editorial sem fazer a arquitetura pagar pedágio eterno.

Também senti o peso bom de publicar itens que vão encontrar pessoas de verdade. As datas e o limite deixaram de ser ideia de vitrine e viraram promessas operacionais. Por isso foi importante conferir cada estado e não tratar o cadastro como formulário preenchido.
