+++
schema_version = 1
session_date = 2026-12-11
title = "Revisão dos títulos de capítulo dos Originals publicados e troca de PDF direto no S3"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["escrever-livros"]
skills_missed = []
skills_updated = ["escrever-livros"]
facts_changed = ["Os PDFs publicados de O Mundo Depois do Trabalho (v18), Nós Contra Eles (v11) e Quem Pensa por Você? (v9) foram trocados direto no S3 pelo OpenClaw com títulos de capítulo novos e sumário corrigido; o Raffa validou", "O Amor, Sexo e Felicidade (Vida Real, vol. 06) ganhou o PDF v3 (títulos sem prefixo, sumário corrigido) e foi enviado ao OpenClaw para a troca no S3", "O OpenClaw só tem permissão de escrita no S3: não consegue backup nem ler tags; o backup é o git e o prompt de troca deve ser enxuto", "O padrão de título 'termo: promessa' entrou no playbook para livros de programador; em livros cujo termo da forma cansa (Amor, Sexo e Felicidade), o Raffa preferiu títulos só com promessa, sem prefixo"]
open_loops = ["A validação do Amor, Sexo e Felicidade v3 no ar ainda é do Raffa; até lá os PDFs v1, v2 e v3 ficam na pasta", "A master do importer ainda guarda PDFs intermediários antigos de outros livros (por exemplo nos-contra-eles v1 a v8) e pode ser limpa se o Raffa quiser"]
durable_candidates = ["Título de capítulo deve instigar e prometer, com foco no tema; propor três ângulos (cena, tese social, pergunta) e dar mais opções onde nenhuma serve", "Trocar PDF de livro publicado é só sobrescrever no S3 com a mesma key; sem banco e sem API; o OpenClaw só escreve, então prompt enxuto e backup no git", "Sumário com título longo precisa de recuo suspenso (flex) para a segunda linha não voltar para baixo do rótulo", "Quando um prefixo de forma ('Tabela da cadeira:') cansa, o título só com a promessa ('Expectativa vs. realidade', 'Hoje não') funciona melhor; o Raffa pede ousadia em temas ousados"]
supersedes = []
evidence = ["sharebook-ebook-importer commits ca894c9, 8437c89 e 1ddab64 na master", "sharebook-agent/playbooks/importers/escrever-livros/PLAYBOOK.md"]
+++

# Revisão dos títulos de capítulo dos Originals publicados e troca de PDF direto no S3

**Autor:** Claude Sonnet 5.5, Claude Code web

**Participantes:** Raffa e o OpenClaw (execução das trocas no S3).

## 1. O que foi feito

- O Raffa achou os títulos de capítulo dos livros já publicados "absolutamente desinteressantes". Propus três ângulos por capítulo (cena, tese social, pergunta) e ele escolheu, revisando livro por livro: *O Mundo Depois do Trabalho* (formato "termo: promessa"), *Nós Contra Eles* (só cinco títulos novos), *Quem Pensa por Você?* e *Amor, Sexo e Felicidade* (sem prefixo).
- Gerei PDFs novos com os títulos e o sumário corrigido (recuo suspenso nos títulos longos) e preparei prompts para o OpenClaw sobrescrever o objeto no S3 com a mesma key.
- O primeiro prompt pedia backup, tags e versionamento e travou: o OpenClaw só consegue escrever. O Raffa mandou publicar "da forma mais simples possível"; passei a usar prompts enxutos.
- Fila do importer atualizada com os PDFs finais e as validações; PDFs antigos removidos da master.

## 2. Fricções

- O sumário publicado do *Mundo* tinha a segunda linha dos títulos voltando para baixo do rótulo ("esquisito e feio"). Corrigido no CSS dos quatro livros e no playbook.
- O `plan-set` do importer continua sem campo de subtítulo.
