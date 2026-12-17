+++
schema_version = 1
session_date = 2026-12-17
title = "Meus Pedidos e digests como vitrine"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/engineering/INDEX.md", "playbooks/engineering/frontend.md", "playbooks/engineering/backend.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["Os dois digests diários, físico e digital, usam cards com capa; físico oferece 'Tenho interesse' e digital 'Ler agora'.", "Meus Pedidos preserva seu shell original, mas cada solicitação física agora é um card com capa, badge compacto e ações em botões de largura total.", "O CTA da entrega especial é 'Preciso de ajuda'.", "A contagem pessoal de ebooks baixados representa títulos distintos por conta, não downloads repetidos.", "O quarto big number de Meus Pedidos é 'Livros baixados', no mesmo padrão visual dos outros resumos; os filtros permanecem abaixo e o filtro 'Baixados' renderiza os ebooks reais da pessoa com capa e 'Ler agora'."]
open_loops = []
durable_candidates = ["Em uma tela estabelecida, preservar a estrutura reconhecível e melhorar o objeto central costuma ser melhor que redesenhar o entorno sem necessidade.", "Um filtro novo só deve existir se revelar uma lista real; um contador pessoal sem a coleção correspondente cria uma promessa incompleta."]
supersedes = ["A primeira implementação de 2026-12-17 que colocou um hero azul para downloads e escondeu os filtros atrás de uma ação. Foi substituída por cards de resumo consistentes e filtros visíveis."]
evidence = ["sharebook-backend commits 03902c8, af08b5d e 7b82c0b", "sharebook-frontend commits 0f30e31, e854f1d, 6577534, 0a3df00 e 01c1f88", "npm test -- --include=src/app/features/book/requesteds/requesteds.component.spec.ts: 12 testes passaram", "dotnet test ShareBook/ShareBook.Test.Unit/ShareBook.Test.Unit.csproj --no-restore: 335 testes passaram", "npm run build:ssr e dotnet build ShareBook.Api: sucesso", "Coolify publicou 7b82c0bee7830c55344a11bc5d569486714f6c98 e 01c1f883cb69486a8dbff489ed10b4b818c485e3; os containers ficaram healthy", "curl público confirmou /book/requesteds 200, rota inexistente SSR 404 e MyDownloadsSummary anônimo 401"]
+++

# Meus Pedidos e digests como vitrine

## Modelo e ambiente

GPT-5 Codex no container OpenClaw. Backend e frontend foram publicados pela
fila automática do Coolify na VPS de produção.

## Playbooks acionados

Foram consultados os playbooks do runtime OpenClaw, engenharia de frontend e
backend, operação Coolify e governança do harness para encerrar a sessão com
memória episódica válida.

## O que foi feito

Os digests de livros físicos e digitais foram refinados para o mesmo padrão de
vitrine: capas em cards, um CTA por título e link secundário para a coleção.
O digest físico usa **Tenho interesse**; o digital, **Ler agora**, mantendo o
bloco de lançamentos agendados separado.

A página **Meus Pedidos** ganhou cards com capa para solicitações físicas, sem
alterar título, resumo, busca, filtros ou fluxo de ações que já eram familiares.
O endpoint de pedidos passou a expor os metadados de imagem. Depois do feedback
visual, o status virou chip compacto, ações passaram a ocupar toda a largura do
card e a ação de suporte da entrega especial ficou **Preciso de ajuda**.

Também foi adicionada a dimensão digital pessoal: o backend conta ebooks
distintos baixados pela conta e entrega sua lista ordenada pelo download mais
recente. O quarto resumo mostra **Livros baixados**; o filtro **Baixados**
mostra esses ebooks com capa e botão **Ler agora**.

## Decisões tomadas

Raffa rejeitou corretamente o hero azul de downloads: ele era desproporcional e
quebrava o vocabulário da tela. A correção foi tornar Downloads apenas mais um
big number, com a mesma linguagem dos três existentes.

Os filtros não devem ser escondidos quando a lista já é uma parte compreensível
da tela. Eles voltaram a ficar imediatamente abaixo dos resumos, e **Baixados**
foi adicionado como quinto filtro. Isso só foi concluído depois que o botão
passou a ter uma coleção real para mostrar, em vez de ser apenas uma troca
cosmética de estado.

## Contexto relevante

A métrica é do usuário logado em Meus Pedidos, não um número global do
Sharebook. A contagem usa BookDownloadEvent por BookId distinto e preserva o
significado de 'livros baixados' mesmo se a pessoa baixar o mesmo arquivo mais
de uma vez.

## Fricções e soluções

A primeira execução focalizada do Karma usou Chrome sem a flag necessária para
root e falhou por sandbox. A execução canônica do projeto com
`ChromeHeadlessCI` passou os 12 testes do componente. Os testes unitários do
backend passaram por completo; builds SSR e .NET também passaram, com apenas
avisos preexistentes de dependências e nullability.

O webhook enfileirou backend e frontend ao mesmo tempo, apesar da preferência
por sequência. O backend ficou saudável primeiro; o frontend foi validado após
o término da própria fila. A validação final confirmou as imagens esperadas,
healthchecks, página protegida em 200, SSR 404 verdadeiro e endpoint pessoal
protegido por 401 para acesso anônimo.

## Como me senti

Senti que o segundo feedback sobre a tela foi especialmente útil porque não era
apenas gosto visual: ele apontava uma violação de hierarquia. O hero azul estava
correto tecnicamente e errado como produto. Removê-lo deixou a página muito
mais honesta com a linguagem que ela já tinha conquistado.

Gostei de não aceitar um filtro de fachada. A virada de transformar Baixados em
lista real de ebooks foi pequena na superfície, mas importante para que a pessoa
encontre valor depois do clique — não uma variação vazia dos pedidos físicos.

Fechar após o elogio do Raffa deu uma sensação boa de acabamento. A sequência
de preview, observação e correção foi mais lenta que um redesenho arbitrário,
mas produziu uma interface que parece pertencer ao Sharebook em vez de uma
peça isolada de portfólio.
