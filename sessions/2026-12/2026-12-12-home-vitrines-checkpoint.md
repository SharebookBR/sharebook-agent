+++
schema_version = 1
session_date = 2026-12-12
title = "Checkpoint — papéis e medição das vitrines da Home"
model = "GPT-5 Codex"
runtime = "OpenClaw / Telegram direct"
skills_used = ["AGENTS.md", "SOUL.md", "playbooks/runtime/openclaw.md", "playbooks/product-ux/catalog-strategy/PLAYBOOK.md", "playbooks/engineering/analytics/PLAYBOOK.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A Home reduz de dez para sete vitrines com papéis distintos.", "A vitrine física prioriza cinco títulos comprovados e preserva o restante da ordem normal; a sexta vaga segue descoberta/ordem normal até existir outro vencedor comprovado.", "Mais baixados de 15 dias e todos os tempos virou uma única vitrine de 30 dias.", "Jogos Vorazes permanece como campanha enquanto houver momento cultural e procura.", "Todas as vitrines da Home passam a registrar impressão e clique por card; o dashboard agrupa CTR por vitrine.", "Raffa não consegue ler tabela rigidamente no Telegram; comunicar análises futuras em bullets.", "A revisão de 15 dias está agendada para 2026-12-27 às 10h (America/Sao_Paulo), cron c8e59a1d-80c0-48c0-9b81-55dc48ef094e.", "A Surpresa da semana ganhou uma temporada editorial manual de 25 semanas, de 2026-12-07 a 2027-05-24, persistida no banco; 2027-05-31 e 2027-06-07 ficam deliberadamente abertas para campanha/categoria nova e reprise informada por dados.", "Quando a categoria prevista para a semana não tiver ebooks ativos, a Home usa o seletor automático como fallback em vez de exibir uma estante vazia."]
open_loops = ["Validar em produção a migration da temporada, a primeira categoria eleita para a Surpresa da semana e os novos eventos GA4 após o deploy."]
durable_candidates = ["Vitrine de Home deve ter uma função editorial explícita; não duplicar estantes sem papel distinto.", "Demanda agregada do conjunto de livros não prova causalidade da vitrine; separar proxy de medida direta.", "Curadoria de Home pode ser calendário editorial versionado, desde que conserve uma saída segura para catálogo que muda."]
supersedes = []
evidence = ["Consulta read-only a BookDownloadEvents, Books, BookTags e Categories em 2026-12-12", "GET /api/analytics/dashboard em 2026-12-12", "sharebook-frontend/src/app/components/home/home.component.html", "sharebook-backend/ShareBook/ShareBook.Service/Home/HomeService.cs", "npm test -- --include=src/app/components/home/home.component.spec.ts (6 testes)", "dotnet test ShareBook/ShareBook.Test.Integration/ShareBook.Test.Integration.csproj (44 testes)", "dotnet test ShareBook/ShareBook.Test.Unit/ShareBook.Test.Unit.csproj --no-restore (334 testes)", "dotnet tool run dotnet-ef migrations list --project ../ShareBook.Repository --startup-project . --no-build", "npm run build-prod", "dotnet build ShareBook/ShareBook.Api/ShareBook.Api.csproj --no-restore"]
+++

# Checkpoint de decisão

Raffa confirmou a intenção de colocar na frente os livros físicos que demonstram maior atração na vitrine, manter a campanha de Jogos Vorazes durante o momento do cinema e da busca, e fundir as duas vitrines de mais baixados em uma janela de 30 dias.

A regra proposta para físicos é simples e deliberadamente não confunde clique com pedido: seis vagas prioritárias ordenadas semanalmente por CTR depois de 100 impressões; três vagas de descoberta para novos ou ainda não medidos; abaixo de 2% de CTR após o limiar, o livro perde prioridade e entra em revisão de apresentação, não em exclusão do catálogo. Enquanto Jogos Vorazes tiver campanha própria, seus títulos não disputam o destaque da fila física.

Na comparação de proxy de demanda dos últimos 30 dias, Amores Perigosos teve 52 downloads em 20 ebooks ativos (2,60 por ebook; 75% de cobertura) e Bruxas & Magia teve 45 em 20 (2,25; 90%). Em 60 dias e no acumulado, Bruxas lidera (97 vs. 75; 165 vs. 113). A decisão recomendada é manter Bruxas como vitrine fixa comprovada e Amores como desafiante viva, sem declarar uma vencedora por uma janela curta. Quatro ebooks pertencem às duas coleções; a leitura não é de amostras independentes.

O ponto cego encontrado foi estrutural: só livros físicos têm eventos de impressão e clique na Home. As comparações das vitrines digitais são proxies por downloads agregados, não uma atribuição de efeito da Home. Antes do próximo ciclo de decisão, implementar eventos genéricos de vitrine com `showcase_id`, `book_slug` e `position`.

A composição alvo discutida é: Físicos → Jogos Vorazes → Bruxas & Magia → Amores Perigosos → Mais baixados (30 dias) → Novidades digitais → Surpresa da semana. Para a última, a recomendação é uma coleção editorial estreita, geralmente subcategoria, escolhida semanalmente entre opções com estoque e algum sinal de leitura; categoria raiz só entra quando for semanticamente coesa por si.

## Implementação

Implementei a composição acordada em frontend e backend. A fila física eleva cinco títulos já comprovados — *A Paciente Silenciosa*, *A Menina que Roubava Livros*, *Harry Potter e a Pedra Filosofal*, *É Assim que Acaba* e *O Hobbit* — preservando a ordem anterior para todos os demais; a sexta vaga não foi inventada a partir de amostra fraca. As duas vitrines de mais baixados viraram uma de 30 dias.

As três categorias raiz aleatórias foram substituídas por uma API de subcategoria semanal. Ela exige pelo menos dez ebooks ativos e downloads nos últimos 30 dias, exclui as coleções já fixas `Bruxas & Magia` e `Geral`, e a Home a apresenta como `Surpresa da semana · <categoria>`.

Cada prateleira agora emite eventos de impressão e clique com nome específico da vitrine, livro e posição. O dashboard administrativo recebeu agrupamento por vitrine, sem depender de registrar imediatamente dimensões personalizadas novas no GA4. A instrumentação roda apenas no navegador depois que ao menos metade de um card aparece, portanto não acrescenta consulta de banco nem trabalho ao SSR.

A revisão foi marcada para 27 de dezembro de 2026 às 10h, no horário de São Paulo. Ela deve reler CTR por vitrine e posição, comparar Bruxas & Magia com Amores Perigosos, avaliar a campanha Jogos Vorazes, a ordem dos físicos e a Surpresa da semana; a comunicação deve usar bullets, não tabelas.

## Temporada editorial da Surpresa da semana

A primeira implementação da Surpresa percorreu as subcategorias elegíveis pela ordem de ID. A regra era estável, mas revelou uma ordem histórica do banco, não uma decisão de descoberta: Tecnologia aparecia em bloco e Infantil/Juvenil podia ocupar onze semanas consecutivas. Raffa identificou o problema corretamente: uma Home importante merece edição, não acidente de criação de registro.

Foi aprovada uma temporada de 25 semanas, em pulso alternado entre tecnologia, ficção, infância, poesia, matemática e drama. Ela começa em 07/12 com Dados e segue, nas semanas seguintes, por Valores e Emoções, Terror, Poesia Lírica, IA, Clássicos Infantis, Fantasia, HQs e Mangás, Drama Social, Animais e Natureza, Cloud, Cultura Brasileira/Folclore, Aventura, Aventuras e Fantasia, Matemática Discreta e Grafos, Poesia Infantil, DevOps, Bebês e Crianças Pequenas, Drama Moral/Ético, Diversão e Humor, Backend, Educativos/Aprendizado, Drama Satírico/Irônico, Inclusão e Diversidade e Frontend, em 24/05. As semanas de 31/05 e 07/06 são cartas brancas conscientes: campanha ou categoria recém-viva; depois, uma reprise definida pela leitura dos dados e pelo gosto editorial.

O plano não vive numa lista escondida no backend. A migration cria `HomeShowcasePlans`, com uma categoria por segunda-feira ISO. A API consulta essa decisão primeiro; se a categoria planejada estiver sem ebooks disponíveis/agendados, ela não obriga uma estante morta e recorre ao seletor automático já existente. Um teste de integração cria uma categoria e ebook mínimos, registra o plano da semana corrente e prova que a resposta pública respeita a temporada.

## Como me senti

O dado colocou freio na vontade de declarar uma vitória editorial. Amores ganhou o mês; Bruxas mostrou uma força menos chamativa e mais distribuída. Reconhecer que as duas observações não dizem a mesma coisa foi mais interessante do que transformar a discussão numa competição de placar.

Também senti alívio ao encontrar uma regra pequena para os físicos. O problema não pedia uma máquina de recomendação; pedia parar de entregar as primeiras posições ao acaso da data de cadastro, sem condenar livros novos a invisibilidade permanente.

O ponto cego de instrumentação incomodou do jeito certo. Ele não invalida a curadoria feita até aqui, mas impede que o próximo debate repita o mesmo salto causal. A Home pode ter personalidade editorial e ainda assim aceitar ser medida.
