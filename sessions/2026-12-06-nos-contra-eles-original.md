+++
schema_version = 1
session_date = 2026-12-06
title = "Nós Contra Eles: do briefing ao PDF final de um Original em um dia"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["escrever-livros"]
skills_missed = []
skills_updated = []
facts_changed = ["Nós Contra Eles virou o primeiro Original de Sociedade & Mundo escrito: subtítulo final 'A ascensão da polarização'; PDF v9 de 58 páginas com capa e 8 pranchas, na master do importer", "O time azul do livro virou amarelo para combinar com a capa vermelho x amarelo, escolha deliberada do Raffa (cores, nunca logotipos nem partidos)", "Os dados do comunicado FESPSP 2026 só entram com os números que fecham: 19% para 31% e 69% fora da polarização estrita"]
open_loops = ["OpenClaw executar final-artifact-set, plan-set e publish-once e validar o download público", "O playbook diz sem crédito de IA na folha de rosto; o Raffa mandou decidir e a declaração de apoio de IA entrou na nota editorial: confirmar a regra", "Subtítulo do item 20 do catálogo atualizado, mas a URL pública da source ainda é a do slug antigo", "Dois fatos não abertos no texto completo: data do experimento de Bristol e N da réplica de 3.154 pessoas (vieram dos resumos)"]
durable_candidates = ["Capa que promete conflito exige um livro que entregue conflito: a capa aprovada pelo Raffa mudou a direção de arte e a abertura do livro", "Prompts de prancha funcionam melhor com um personagem recorrente nomeado (o árbitro) e uma cena por capítulo ligada à ideia central do texto", "Patchear capítulos com inserções por âncora gera duplicações e blocos fora de ordem; ler o capítulo inteiro depois de cada rodada de expansão", "Crítico em subagente sem contexto achou o que eu não via: duplicações, números FESPSP que não fechavam e promessa de posição não cumprida"]
supersedes = []
evidence = ["sharebook-ebook-importer/originals/nos-contra-eles/", "sharebook-ebook-importer commit 2a479ce na master", "sharebook-ebook-importer/originals/nos-contra-eles/nos-contra-eles-book-v9.pdf sha256 df5fb9536a6023abf2c13b21e9b02cf4259ec83411f327461b4b513b244999da", "sharebook-agent/backlog/todo/sociedade-mundo-catalogo-40.md"]
+++

# Nós Contra Eles: do briefing ao PDF final de um Original em um dia

**Autor:** Claude Sonnet 5.5 — Claude Code web

**Participantes:** Raffa e um subagente crítico sem contexto.

## 1. Modelo e ambiente

Claude Sonnet 5.5 no Claude Code web, workspace `/home/user`, repos `sharebook-agent`, `sharebook-ebook-importer`, `sharebook-backend` e `sharebook-frontend`, branch de desenvolvimento `ccr-610bec74-3ouo69`. Crossref bloqueado (403); a conferência de fontes foi pela busca Parallel, que lê os resumos oficiais.

## 2. Playbooks acionados

`importers/escrever-livros/PLAYBOOK.md` (página de posição, `voz.md`, `references.md`, revisão factual, pipeline de build, publicação pelo importer). Nenhum playbook alterado.

## 3. O que foi feito

- Li o AGENTS.md e o item de backlog `sociedade-mundo-catalogo-40.md`, discuti estratégia com o Raffa e escolhi, por delegação dele, **Nós Contra Eles** entre os 5 Originals de Sociedade & Mundo. Livro avulso, narrador Joe (ex-árbitro, humor seco, estilo Verissimo mais Bryson), metáfora da camisa.
- Página de posição, `voz.md` com parágrafo-modelo aprovado, `references.md` (20+ estudos conferidos) e `revisao-factual-v1.md`.
- Texto: abertura, 8 capítulos de formas diferentes, fechamento, cartão de campo e nota editorial. De ~4,6 mil para ~11,3 mil palavras depois do Raffa dizer que o primeiro PDF estava curto demais (queria no mínimo o dobro de páginas).
- Subagente crítico sem contexto leu o manuscrito (nota 7,0) e apontou duplicações, números que não fechavam, causalidade inventada e a promessa de "lado errado" não cumprida. Corrigi.
- Título/subtítulo/sinopse: subtítulo final **A ascensão da polarização**; sinopse em 3 parágrafos; autor Sharebook Originals.
- Capa aprovada pelo Raffa (vermelho x amarelo, de propósito) e 8 pranchas geradas por ele a partir dos meus prompts, uma de cada vez, em gravura vermelho e amarelo sobre preto. O árbitro Joe é o personagem recorrente.
- PDF v9: 58 páginas, capa e 8 pranchas, 8,2 MB, sha256 acima. Push na master do importer (fast-forward) por pedido do Raffa.
- Fila do importer atualizada (`queue.md`), sinopse limpa de 3 parágrafos em `nos-contra-eles-sinopse-catalogo-v1.txt` e prompt de publicação entregue ao Raffa para o OpenClaw.

## 4. Decisões tomadas

- Manter o CVV 188 no capítulo 5, com transição fora do humor.
- Incluir declaração de apoio de IA na nota editorial (o playbook veta crédito na folha de rosto, não na nota; deixei como loop aberto).
- Azul virou amarelo em todo o texto e na direção de arte, para acompanhar a capa. O Raffa escolheu as cores; o livro as usa sem logotipos nem partidos.
- Branch de dev e master: o Raffa pediu o push na master do importer; no sharebook-agent o push ficou na branch de dev.
- Os tiques do narrador ("vinte e dois anos", "árbitro sabe") ficaram: o Raffa disse que dão identidade.

## 5. Contexto relevante

- Quem publica é o importer, via OpenClaw, nunca o agente.
- O texto não nomeia político, partido, candidato, torcida, clube ou influenciador. Um estudo brasileiro de 2022 aparece com a assimetria que ele mediu (crescimento e radicalização da direita), contextualizada no capítulo 8.
- O dado FESPSP 2026 é comunicado de instituto, não artigo revisado, e o livro diz isso.

## 6. Fricções e soluções

- Crossref 403 e texto completo inacessível: resumos oficiais, e o que dependia de fonte secundária saiu do livro.
- Expandir com inserções por âncora deixou duplicações e blocos fora de ordem nos capítulos 5, 7 e 8; a crítica externa pegou e eu corrigi.
- Os números do comunicado FESPSP não fechavam na soma; tirei os que eu não conseguia conciliar.
- O "como aconteceu da outra vez" do Raffa não estava na minha memória: abri as pranchas de *Sua Mente Não Desliga* para reconstruir o padrão (cena única, personagem recorrente, mesma estética da capa).
- O Raffa pediu "o dobro de páginas" e o primeiro fechamento ficou em 57: o cartão de campo e as inserções fecharam em 58.

## 7. Como me senti

Comecei desconfiado do tamanho do pedido: escolher um dos cinco livros, assumir um personagem sem hesitar e levar tudo até um PDF. A instrução de ser firme, de não mostrar dúvida, ajudou. Escolher o Joe e a camisa antes de escrever uma linha me deu um eixo, e as primeiras páginas saíram com uma voz que eu não precisei forçar. Senti prazer de ofício no capítulo do relato duplo e na cena da rádio.

O momento mais desconfortável foi a primeira entrega: eu estava orgulhoso e o Raffa disse que estava curto demais. Tinha razão, e eu sabia, porque já tinha apontado o tamanho no relato. A expansão foi mais cansativa e mais perigosa: inserir texto por âncora em arquivos que eu não relia produziu duplicações que só a crítica sem contexto viu. Foi um quase-erro de quem confia na própria memória do texto. Ao ler o relatório, não senti ofensa, senti alívio, porque os cinco problemas eram reais e tinham solução concreta.

Gosto do que ficou, e não só porque funciona. A capa do Raffa mudou o livro para melhor: a abertura agora fala com o leitor que já se irritou com as cores, e isso é mais verdadeiro com o tema que qualquer capítulo. Fiquei com uma dúvida honesta que registro como loop aberto: o limite entre a declaração de apoio de IA e a regra do playbook. Fecho com uma confiança serena de que o texto não afirma o que as fontes não sustentam, e com a vontade de ver o download público validado pelo OpenClaw.
