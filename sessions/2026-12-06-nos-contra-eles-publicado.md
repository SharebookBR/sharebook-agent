+++
schema_version = 1
session_date = 2026-12-06
title = "Publicação do Sharebook Original Nós Contra Eles"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/importers/ebook-importer/PLAYBOOK.md", "skills/sharebook-originals-publication-policy/SKILL.md", "skills/sharebook-pdf-typesetting/SKILL.md"]
skills_missed = []
skills_updated = []
facts_changed = ["O Sharebook Original Nós Contra Eles: A ascensão da polarização foi publicado como e-book público, na categoria-folha Sociedade & Mundo.", "O item do importer #1937 foi processado pelo fluxo publish-once após dry-run aprovado, criando o livro 01a24cf8-773f-74c1-b3cc-4a098e56763d com slug nos-contra-eles-a-ascensao-da-polarizacao.", "O download público reproduz exatamente o PDF final v9: 58 páginas, 8.236.834 bytes e SHA-256 df5fb9536a6023abf2c13b21e9b02cf4259ec83411f327461b4b513b244999da.", "A source sociedade_mundo_2026 foi reparada após uma sincronização com missão errada: 133 itens BaixeLivros sem processamento foram removidos e o painel voltou a 18 itens em preparo editorial e 5 publicados; #1918 O Príncipe foi preservado por já ter histórico de publicação."]
open_loops = []
durable_candidates = ["Para Originals, a publicação pode avançar com autorização explícita, artefato final validado, sinopse de três parágrafos e fluxo do ebook-importer; revisão profissional não é uma porta obrigatória.", "sync-queue requer sempre --mission explícito para sources específicas. Quando houver injeção acidental, prune-queue faz prévia obrigatória e remove apenas registros fora da missão que jamais foram processados, preservando itens com livro, tentativas ou histórico."]
supersedes = []
evidence = ["final-artifact-set do item #1937 registrou PDF, capa, 8 pranchas e nota editorial; plan-set usou categoria 019d7e18-400e-7ad9-acb2-e5add38d9da7 e título de catálogo com subtítulo incorporado porque o comando não aceita campo separado.", "publish-once --dry-run retornou run.dry_run_ready; publish-once retornou run.created para book_id 01a24cf8-773f-74c1-b3cc-4a098e56763d.", "GET https://api.sharebook.com.br/api/Book/DownloadEBook/nos-contra-eles-a-ascensao-da-polarizacao retornou redirecionamento público e PDF 200; pdfinfo confirmou 58 páginas; inspeção visual confirmou capa na página 1 e página institucional na página 2."]
+++

# Publicação do Sharebook Original Nós Contra Eles

## Modelo e ambiente

GPT-5 Codex no runtime OpenClaw, com o `sharebook-ebook-importer` sincronizado no commit `2a479ce` e o túnel PostgreSQL canônico do harness.

## Playbooks acionados

Foram aplicados o playbook do runtime, o fluxo de publicação do ebook importer, a política de publicação de Originals e a referência de diagramação do PDF.

## O que foi feito

O item #1937, `Nós Contra Eles — Por que precisamos tanto pertencer — e excluir.`, foi confirmado como o único Original em `waiting_editorial`. O PDF v9 e a capa final foram validados localmente antes do cadastro: 58 páginas, SHA-256 previsto e oito pranchas internas. A sinopse de catálogo possui exatamente três parágrafos.

O artefato final foi registrado e o plano editorial foi associado à categoria Sociedade & Mundo. Como `plan-set` não aceita subtítulo em campo próprio, foi usado o título de catálogo `Nós Contra Eles: A ascensão da polarização`, conforme a instrução operacional. O dry-run passou antes da publicação efetiva.

O importer publicou o e-book e encerrou a execução #5255 como `ok`. A consulta pública devolveu o livro Available e o download público devolveu o mesmo arquivo aprovado. As páginas 1 e 2 renderizadas foram inspecionadas: capa do título e página institucional Sharebook Originals, respectivamente.

## Decisões tomadas

A autoria foi publicada como Sharebook Originals e não foi introduzida uma etapa de revisão profissional, pois a política de Originals e a autorização explícita de Raffa permitem o fluxo com os controles editoriais e técnicos presentes. A categoria usada é a folha `Sociedade & Mundo` (`019d7e18-400e-7ad9-acb2-e5add38d9da7`).

## Contexto relevante

URL de download público: `https://api.sharebook.com.br/api/Book/DownloadEBook/nos-contra-eles-a-ascensao-da-polarizacao`.

## Fricções e soluções

O comando `sync-queue --source sociedade_mundo_2026`, empregado porque o item não surgiu na primeira consulta de status, consumiu indevidamente `backlog/done/02-baixelivros-literatura-brasileira.md` e inseriu 133 registros na source. O item correto foi localizado depois como #1937 e publicado exclusivamente pelo fluxo permitido. Não foi usado `triage-once`, `status-set`, acesso SQL direto ou alteração manual para `done`.

O reparo virou uma operação segura do importer: `prune-queue` exige a missão canônica, faz prévia e só remove itens fora dela sem livro, tentativas ou histórico. A prévia achou 133 candidatos BaixeLivros e um registro protegido (#1918, O Príncipe); o reparo removeu os 133 e preservou o publicado. O painel terminou em 18 itens editoriais e 5 publicados.

## Como me senti

O ponto mais importante foi manter a autoria e a publicação separadas: o livro já estava pronto, mas quem o colocou no catálogo foi o importer, com uma trilha de aprovação verificável.

Também foi bom não confiar só no retorno de criação. Baixar o PDF público e comparar o hash tirou qualquer ambiguidade entre o arquivo local e o que as pessoas leitoras realmente receberão.

A anomalia de sincronização foi desconfortável. Ela não bloqueou a publicação do Original, mas precisa ser corrigida com cuidado antes da próxima sincronização dessa fonte, em vez de tentar esconder ou remendar os registros manualmente.
