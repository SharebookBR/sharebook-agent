+++
schema_version = 1
session_date = 2026-12-11
title = "Quem Pensa por Você?: do briefing ao PDF final do terceiro Original de Sociedade & Mundo"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["escrever-livros"]
skills_missed = []
skills_updated = ["escrever-livros"]
facts_changed = ["Quem Pensa por Você? (subtítulo 'O preço da sua atenção.') virou o terceiro Original de Sociedade & Mundo preparado nesta linha: PDF v8 de 43 páginas com capa e 10 pranchas em aquarela com nanquim, na master do importer (commit 1e8f07c)", "O livro foi publicado pelo OpenClaw em 2026-12-11 (ID 1938, slug quem-pensa-por-voce) e a validação pública bateu: 43 páginas, 10.070.644 bytes e sha256 a45a0d32…dda1e8", "Por decisão do Raffa em 2026-12-09, o trabalho vai sempre direto na master, em todos os repos", "O playbook escrever-livros ganhou a seção de lições deste livro (personagem como âncora, senso comum e relatos inventados, títulos de capítulo, variedade de pranchas, prompts em bloco markdown)"]
open_loops = ["O plan-set do importer não tem campo de subtítulo: o subtítulo 'O preço da sua atenção.' só aparece na capa e na folha de rosto do PDF", "O estudo de Guess e outros (2023) foi mantido fora do corpo e entra na nota editorial como o outro lado; a posição do livro é sobre atenção, não sobre convicção política"]
durable_candidates = ["Personagem-âncora não vai para título, subtítulo, capa nem sinopse; a sinopse fala com o leitor", "Senso comum e relatos inventados de gente comum antes de ciência; no máximo um dado por capítulo, dito por uma pessoa da cena", "Receita repetida entre capítulos é o primeiro defeito apontado por leitor frio: quebrar a forma e os finais de propósito", "Coadjuvante com desejo e erro, arco com custo e recaída", "Título de capítulo que descreve o objeto da forma desinteressa: propor três ângulos (cena, tese social, pergunta) e dar mais opções quando nenhuma serve", "Pranchas: variar câmera, escala e ambiente a cada uma; prompts em bloco markdown, um por vez; o Raffa pode trocar, acrescentar e reordenar", "Trabalhar na master e trazer só os commits do livro com cherry-pick"]
supersedes = []
evidence = ["sharebook-ebook-importer/originals/quem-pensa-por-voce/", "sharebook-ebook-importer commit 1e8f07c na master", "sharebook-agent/playbooks/importers/escrever-livros/PLAYBOOK.md"]
+++

# Quem Pensa por Você?: do briefing ao PDF final do terceiro Original de Sociedade & Mundo

**Autor:** Claude Sonnet 5.5, Claude Code web

**Participantes:** Raffa e dois subagentes críticos sem contexto.

## 1. Modelo e ambiente

Claude Sonnet 5.5 no Claude Code web, repos `sharebook-agent` e `sharebook-ebook-importer`. Primeiro na branch de desenvolvimento e, a partir de 2026-12-09, direto na master. A busca da Parallel funcionou e usei resumos e páginas oficiais.

## 2. Playbooks acionados

`importers/escrever-livros/PLAYBOOK.md` (página de posição, `voz.md`, dossiê de fontes, pipeline de build copiado do livro anterior). Atualizei o playbook com as lições deste livro.

## 3. O que foi feito

- Escolhi, entre os 3 Originals restantes, **Quem Pensa por Você?**. Narradora e arco aprovados pelo Raffa: Dora, 41 anos, dona de uma papelaria, com a metáfora da vitrine e capítulos em forma de objetos da loja.
- O Raffa pediu menos ciência e mais senso comum, com relatos de gente comum na internet. Reescrevi o plano: relatos inventados, no máximo um dado por capítulo.
- Escrevi a v1 (~7,1 mil palavras) e dois críticos sem contexto a avaliaram: receita repetida, arco decretado, relatos com voz única, final fraco, capítulo 2 e 7 fracos, hedges. Apliquei na v2 (~5,7 mil palavras): finais secos, coadjuvantes com desejo e erro, recaída, relatos mais feios, final em ação com custo.
- Título e subtítulo: **Quem Pensa por Você? / O preço da sua atenção.** Sinopse proposta, sem o nome da personagem, a pedido do Raffa.
- Capa aprovada (o Raffa a gerou: o feed néon num metrô cheio). Miolo em aquarela com nanquim: 8 pranchas e o abraço final. O Raffa reclamou da repetição das três primeiras; mudei a câmera a cada prancha. O Raffa fez a do capítulo 8 (a escada) e escolheu o abraço como último quadro.
- Títulos de capítulo novos, escolhidos pelo Raffa entre opções (cena, tese social, pergunta): "Quarenta minutos que você não lembra", "De graça sai mais caro", "Você é o freguês ou a mercadoria?" e os demais.
- PDF v8: 43 páginas. Estado na master do importer.

## 4. Decisões tomadas

- Estudo de Guess e outros (2023) fora do corpo, na nota editorial.
- Personagem como âncora: sem nome na sinopse nem na capa.
- Relatos inventados, não copiados; a nota editorial declara.
- Pranchas: vitrine nova junto ao Fechamento; abraço depois do Fechamento, antes da nota editorial.
- Master direta em todos os repos (2026-12-09).

## 5. Contexto relevante

- O livro foi publicado pelo importer em 2026-12-11 (ID 1938) e a fila marca "PUBLICADO ... Não republicar".
- A nota editorial declara o apoio de IA.

- O tênis do cartão flutuante da capa parecia ter o símbolo de uma marca; o Raffa conferiu e disse que o símbolo é diferente da marca famosa, então a capa fica como está.

## 6. Fricções e soluções

- O primeiro plano era científico demais; o Raffa pediu senso comum e relatos.
- Os capítulos repetiam a mesma receita; reescrevi com formas e finais diferentes.
- As três primeiras pranchas repetiram o enquadramento ("muito repetitivas"); passei a variar câmera e escala.
- Títulos de capítulo "absolutamente desinteressantes"; passei a propor três ângulos por capítulo.
- A linha órfã da abertura no PDF foi resolvida reduzindo o espaço sob os títulos.
