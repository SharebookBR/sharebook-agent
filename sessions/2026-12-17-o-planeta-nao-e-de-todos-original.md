+++
schema_version = 1
session_date = 2026-12-17
title = "O Planeta Não É de Todos: do mestre Josué de Castro ao PDF de 117 páginas publicado"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["escrever-livros"]
skills_missed = []
skills_updated = ["escrever-livros"]
facts_changed = ["O Planeta Não É de Todos (subtítulo 'Quem lucra. Quem paga. Quem cala.') virou o quarto Original de Sociedade & Mundo: PDF v8 de 117 páginas com capa e 12 pranchas em gravura de duas cores, publicado pelo OpenClaw em 2026-12-17 (ID 1940, slug o-planeta-nao-e-de-todos) e validado pelo download público: 117 páginas, 12.916.119 bytes, sha256 bd81a3c7…541", "O livro foi escrito na voz e no método de Josué de Castro (Geografia da Fome), com agradecimento simples na nota editorial", "O playbook escrever-livros ganhou a seção de lições deste livro (mestre e voz de revolta, dado honesto sem selo, orquestração com subagentes, orçamento de páginas, piada fixa nas pranchas)"]
open_loops = ["O Raffa aprovou o PDF sem leitura integral do manuscrito v2: a troca do PDF no S3 é fácil se alguma frase soar falsa", "O plan-set do importer continua sem campo de subtítulo", "A Anatomia do Poder é o último Original da source sociedade_mundo_2026: voz candidata Milton Santos, a testar com o aquecimento de três capítulos (alternativas Faoro e Darcy Ribeiro)", "O resultado da reunião do Fundo de Perdas e Danos de 15 a 18/12/2026 não foi afirmado no livro"]
durable_candidates = ["Escolher um mestre do segmento e adotar a voz e o método dele; engenharia reversa de aquecimento em três rodadas antes de escrever", "Guia de voz de revolta do mestre (crenças, mecânica da indignação, frases cautelosas proibidas) vale mais que lista de técnicas", "Dado que contraria a tese entra e vira argumento, sem selo de honestidade dito em voz alta", "Fluxo com subagentes: pesquisa por capítulo, guia único de escrita, escritores em paralelo com aberturas próprias, três críticos (um especialista no mestre), v2, verificação com edição direta", "Orçamento de páginas: ~270 palavras por página em 12 pt; inquéritos e divisórias encorpam sem encher", "Piada fixa nas pranchas só onde conta algo; repetição de ambiente é defeito do roteiro", "Prompt de prancha com intenção explicada"]
supersedes = []
evidence = ["sharebook-ebook-importer/originals/o-planeta-nao-e-de-todos/", "sharebook-ebook-importer commit 86273e0 (PDF v8) e efd3d67 (sinopse)", "sharebook-agent/playbooks/importers/escrever-livros/PLAYBOOK.md"]
+++

# O Planeta Não É de Todos: do mestre Josué de Castro ao PDF de 117 páginas publicado

**Autor:** Claude Sonnet 5.5, Claude Code web

**Participantes:** Raffa e dezenas de subagentes (pesquisadores, escritores, críticos e verificador).

## 1. Modelo e ambiente

Claude Sonnet 5.5 no Claude Code web, repos `sharebook-agent` e `sharebook-ebook-importer`, direto na master. Busca da Parallel e fetch do PDF integral de *Geografia da Fome* para estudar o mestre.

## 2. Playbooks acionados

`importers/escrever-livros/PLAYBOOK.md` (página de posição, `voz.md`, dossiê de fontes, pipeline de build). Atualizei o playbook com as lições deste livro.

## 3. O que foi feito

- Escolhi *O Planeta Não É de Todos* (Quem lucra. Quem paga. Quem cala.). O Raffa pediu estudar um grande autor do segmento antes de escrever, escolhi Josué de Castro e o Raffa decidiu: foco total, voz e método dele, opinião dele como a nossa, agradecimento simples no fim.
- Aquecimento por engenharia reversa em três capítulos do Castro (Amazônia, Sertão, Centro e Sul), com notas de voz. A abertura do capítulo 1 foi aprovada pelo Raffa ("absolute cinema").
- Estrutura espelhada nas cinco áreas dele: margem, prato, calor, água e mesa, mais abertura, capítulo 1, culpa, fechamento. Dez títulos escolhidos pelo Raffa entre opções (cena, tese, pergunta).
- O Raffa mandou encorpar para ~120 páginas e delegou as decisões. Quatro pesquisadores, nove escritores, três críticos (um especialista em Castro, nota média 6,3) e um verificador (194 afirmações, 58 correções). Rodei a v2 com um guia da voz de revolta do Castro, a pedido do Raffa.
- Capa aprovada (gerada pelo Raffa), 12 pranchas em gravura em duas cores, PDF com divisórias de parte e cinco inquéritos. v8: 117 páginas, 12,9 MB.
- Sinopse final em 3 parágrafos. O OpenClaw publicou (ID 1940) e a validação bateu.

## 4. Decisões tomadas

- Foco total em um autor e voz dele; agradecimento simples sem ressalva (Raffa).
- Subtítulo "Quem lucra. Quem paga. Quem cala." (escolha do Raffa entre doze variações).
- Dez títulos de capítulo escolhidos pelo Raffa; capítulo 1 virou "Não existe desastre natural".
- Dados contrários à tese entram e viram argumento; nomes de instituto e ONG ficam na lista de fontes.
- Prompts de pranchas com a intenção explicada; piada fixa (a fatura) limitada após o Raffa reclamar.
- Decidi atualizar a sinopse (delegação do Raffa) e a mantive em 3 parágrafos.

## 5. Contexto relevante

- O PDF consultado de Castro é a 10ª edição (texto de 1960): citações sem ano.
- Dados que mudaram o argumento: enchente do RS atingiu todas as classes, o arroz já estava caro antes da enchente, "800 famílias" era meta de programa, a coluna "produção" do Inesc inclui CCC e bandeiras.
- Resta *A Anatomia do Poder*, voz candidata Milton Santos.

## 6. Fricções e soluções

- Pranchas repetidas de novo (enchente em três seguidas; a fatura em quase todas): o Raffa apontou, mudei a regra para só onde conta algo.
- Prometi 120 páginas sem calcular a densidade (saiu 70): dividi em partes, inquéritos e tipografia mais generosa.
- Limite de uso derrubou quatro agentes: retomei por `SendMessage`.
- Mandei um pesquisador "refutar o Castro" contra a intenção do Raffa, que interrompeu e pediu entender a revolta.
- Li os relatórios, não o manuscrito inteiro: disse ao Raffa.
