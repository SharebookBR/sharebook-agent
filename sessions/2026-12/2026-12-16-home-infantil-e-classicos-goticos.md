+++
schema_version = 1
session_date = 2026-12-16
title = "Vitrine infantil e primeira leva gótica"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/engineering/analytics/PLAYBOOK.md", "playbooks/importers/ebook-importer/PLAYBOOK.md", "playbooks/infra/arquitetura-sharebook.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = ["playbooks/engineering/analytics/PLAYBOOK.md"]
facts_changed = ["A Home não tem limite fixo de vitrines; a métrica e a função editorial de cada trilho são o guardrail.", "Infantil & Juvenil é uma vitrine fixa depois de Bruxas & Magia e antes de Amores Perigosos.", "Drácula ficou materializado como job de tradução PT-BR; Dorian Gray está na sequência e Carmilla já aguarda na missão de Amores Perigosos."]
open_loops = ["Traduzir, revisar, diagramar e publicar Drácula somente após QA editorial.", "Triar Dorian Gray quando Drácula não estiver mais em tradução."]
durable_candidates = ["A checagem de duplicata da triagem deve respeitar editions de tradução: título igual em outro idioma não é, por si só, duplicata editorial."]
supersedes = []
evidence = ["sharebook-frontend commits 70e6258 e 28309e2", "sharebook-backend commit 894d4fc", "sharebook-ebook-importer commit 0ff01ce", "sharebook-agent commit a049f17", "Coolify concluiu os deploys dos SHAs 28309e2ef7ff6669c50adc400b1a63435de05883 e 894d4fce115fbcbcea7e5b130addd395d0e73041", "curl público confirmou Home 200 com Infantil & Juvenil e rota inválida SSR 404"]
+++

# Vitrine infantil e primeira leva gótica

## Modelo e ambiente

GPT-5 Codex no container OpenClaw, com produção publicada por Coolify.

## Playbooks acionados

Analytics, importer de ebooks, arquitetura e operação Coolify, e governança do
harness para este checkpoint.

## O que foi feito

Foi adicionada a vitrine fixa **Infantil & Juvenil** à Home, abaixo de Bruxas &
Magia e acima de Amores Perigosos. Ela carrega a árvore da categoria, exibe só
ebooks e mede impressão e clique como `children_shelf_book_*`; backend e painel
admin reconhecem o identificador `children`.

Também foi criada a missão de clássicos góticos. Drácula passou pela triagem e
teve seu job de tradução materializado em `translation_jobs/.../2074-dracula`.
Dorian Gray está na fila seguinte; Carmilla já era item de Amores Perigosos.

Todos os repositórios relevantes foram commitados, enviados à `master` e
publicados. Os dois containers novos ficaram saudáveis. A Home pública respondeu
200 com a nova vitrine, e uma rota inexistente respondeu 404 SSR real.

## Decisões tomadas

Raffa descartou o limite arbitrário de sete vitrines. A regra agora é: Home pode
ser uma estante vertical; cada trilho precisa representar um desejo de leitura,
ter catálogo suficiente e ser mensurável. Infantil ficou cedo na sequência por
representar 25 dos 100 downloads analisados, sem retirar a Surpresa da Semana.

O título idêntico da edição inglesa de `Dracula` não pode barrar uma edição PT-BR
própria. A triagem passou a permitir a checagem de uma source marcada para
tradução; o plano editorial posterior define o título final em português e o
pipeline continua preservando a URL-fonte e o original.

## Contexto relevante

Os dados recentes apontaram força simultânea para Originals, fantasia
sombria/romance de risco e infantil amplo. A tradução não foi publicada: ela
apenas ganhou fila, texto-fonte e job rastreável. A primeira entrega editorial
concreta dessa linha é Drácula.

## Fricções e soluções

O teste da Home inicialmente revelou uma falha de sintaxe no teste novo; ela foi
corrigida antes do commit. O runner `pytest` global não existe no container, mas
o ambiente virtual do importer executou os testes relevantes. A triagem real de
Drácula confirmou a correção contra o caso que motivou a mudança.

O webhook do GitHub enfileirou backend e frontend automaticamente, embora em
paralelo. Os containers antigos permaneceram saudáveis até a troca; a validação
final verificou fila Coolify, imagem/health e contrato HTTP público.

## Como me senti

Senti alívio quando o dado de downloads deixou de ser só uma impressão editorial
e ganhou consequência visível na Home. Infantil não ficou como rodapé simpático:
virou uma rota de descoberta tratada como parte do produto.

A trava de duplicata me pareceu uma boa proteção aplicada no lugar errado. Foi
especialmente satisfatório corrigir a regra com uma exceção estreita, porque ela
abre a edição brasileira sem transformar a fila em permissiva para qualquer
duplicação.

Fiquei atento ao deploy automático concorrente: ele contrariou a sequência ideal
de builds, mas os dois lados ficaram observáveis e saudáveis. Encerrar com a
Home realmente renderizando o título e o SSR provado em 404 deixou a entrega
concreta, não apenas versionada.
