+++
schema_version = 1
session_date = 2026-12-07
title = "O Mundo Depois do Trabalho: do briefing ao PDF final do segundo Original de Sociedade & Mundo"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["escrever-livros"]
skills_missed = []
skills_updated = ["escrever-livros"]
facts_changed = ["O Mundo Depois do Trabalho (subtítulo 'Desemprego ou abundância?') virou o segundo Original de Sociedade & Mundo escrito: PDF v16 de 52 páginas com capa e 8 pranchas em pixel art, na master do importer (commit 5533b2c)", "Crédito de IA passou a ser permitido nos Originals por decisão do Raffa em 2026-12-07; o veto de 2026-10-29 foi revogado no playbook escrever-livros", "O livro foi publicado pelo OpenClaw em 2026-12-07 (ID 1939, slug o-mundo-depois-do-trabalho) e a validação pública bateu: 52 páginas, 5.963.670 bytes e sha256 0481460c…", "O padrão de sinopse do Raffa (pergunta ao leitor, dado como cena, paralelismo, e se, verbos de ação, nada sobre a forma) entrou no playbook, e a sinopse dele é usada verbatim"]
open_loops = ["O CLI do importer não tem --kind próprio para Original autoral ilustrado (o OpenClaw usou final_pdf com 8 pranchas) e o plan-set não tem flag de subtítulo", "A citação de 'era da abundância' no cap. 8 vem de reportagens (Business Insider, The Next Web, Fortune); o Raffa dispensou abrir a transcrição primária", "O dado do FMI (quase 40% dos empregos expostos) ficou fora do livro por falta de nota original aberta"]
durable_candidates = ["Narrador em primeira pessoa, humano e com emoção, vence o narrador que sabe mais que o personagem: o Raffa reprovou a versão 'tediante, sem vida'; o dado só entra pela vida do personagem", "Dado que desmente a vivência do personagem quebra a fidelidade a ele: a METR saiu do livro e ficaram os estudos que confirmam a performance do Wander", "Fonte no meio do texto polui e soa de artigo: o corpo diz 'li que' e 'um estudo', e a lista fica no fim", "Sinopse impecável vende a ideia ao leitor e não descreve o livro; quando o Raffa escreve a sinopse, usar verbatim e extrair a régua", "Crítico externo com a régua da sinopse mediu o livro em 55% da energia e achou o final cauteloso: aplicar a régua do marketing ao miolo, não só à contracapa", "Série de pranchas coesa vem de personagem fixo, piada fixa (sublinhado amarelo) e um fantasma cinza recorrente; pedir 'pixels grandes e visíveis' corrige o estilo híbrido", "Intermediários do PDF não vão para a master: copiar só o estado final com git checkout da branch e remover as versões anteriores"]
supersedes = []
evidence = ["sharebook-ebook-importer/originals/o-mundo-depois-do-trabalho/", "sharebook-ebook-importer commit 5533b2c na master", "sharebook-ebook-importer/originals/o-mundo-depois-do-trabalho/o-mundo-depois-do-trabalho-book-v16.pdf sha256 0481460ce7526433e2ff7e93bbf6ec474e8a3be1c15a4ac6c3c88b6506a50dbe", "sharebook-agent/playbooks/importers/escrever-livros/PLAYBOOK.md"]
+++

# O Mundo Depois do Trabalho: do briefing ao PDF final do segundo Original de Sociedade & Mundo

**Autor:** Claude Sonnet 5.5, Claude Code web

**Participantes:** Raffa e dois subagentes críticos sem contexto.

## 1. Modelo e ambiente

Claude Sonnet 5.5 no Claude Code web, workspace `/home/user`, repos `sharebook-agent` e `sharebook-ebook-importer`, branch de desenvolvimento `ccr-610bec74-3ouo69`. A busca da Parallel bateu no limite gratuito duas vezes e voltou depois. Sem Crossref; usei resumos oficiais.

## 2. Playbooks acionados

`importers/escrever-livros/PLAYBOOK.md` (página de posição, `voz.md`, referências, pipeline de build, publicação pelo importer). Atualizei o playbook: crédito de IA permitido e padrão de sinopse do Raffa.

## 3. O que foi feito

- Escolhi, por delegação do Raffa, **O Mundo Depois do Trabalho** entre os 4 Originals restantes de Sociedade & Mundo, e abri página de posição, `voz.md` e fontes verificadas.
- O Raffa definiu o protagonista: Wander, 28 anos, programador, baixinho, ruivo, de cabelo encaracolado e óculos, encantado e com medo. Metáfora central *deprecated*; capítulos em formatos de programador (changelog, stack trace, post-mortem, code review, issue, README, release notes, pipeline de lançamento); arco do medo à esperança.
- Fontes: experimento e pesquisa de produtividade de programadores, pesquisa de desenvolvedores de 2025, o estudo "Canaries" (Stanford), meta-análises da privação latente de Jahoda, Keynes (1930), revisão da OIT, previsões de produtividade, Epoch AI, IRENA, IEA, FipeZAP, Engels' pause e trabalho novo.
- Escrevi o livro (abertura, 8 capítulos, fechamento, nota editorial, ~8,9 mil palavras) e dois críticos sem contexto o avaliaram: o primeiro pediu menos dado e mais vida; o segundo, com a régua da sinopse do Raffa, mediu 55% da energia e apontou um final cauteloso demais. Corrigi os dois: cenas novas, final ousado ("quero que ninguém precise de emprego para ter casa e comida"), checks do capítulo 8 como tarefas.
- Subtítulo final: **Desemprego ou abundância?** Sinopse: o texto do Raffa, verbatim. Capa aprovada (pintura cinematográfica, ilha com cidade verde em cima e fábrica de ponta-cabeça embaixo). 8 pranchas em pixel art, uma de cada vez, a partir dos meus prompts.
- PDF v16: 52 páginas, 6 MB, capa e 8 pranchas. Estado final copiado para a master do importer (`5533b2c`), com fila atualizada. O OpenClaw publicou no mesmo dia (ID 1939) e a fila foi marcada como publicada.

## 4. Decisões tomadas

- A METR saiu do livro: o resultado dizia ao Wander que ele "só se achava rápido", e o Raffa pediu fidelidade ao personagem.
- O corpo do texto não carrega fonte; só o nome de Elon Musk aparece, uma vez, no capítulo 8, atribuído a uma declaração pública documentada.
- Crédito de IA permitido: a nota editorial declara o apoio de IA, e o playbook mudou.
- Pixel art nas pranchas e pintura cinematográfica na capa, por escolha do Raffa.
- Importer na master com cópia do estado final e sem as versões intermediárias do PDF. O push do sharebook-agent para a master foi autorizado pelo Raffa ("deixe tudo pronto na master").

## 5. Contexto relevante

- Quem publica é o importer, via OpenClaw, nunca o agente. A fila agora diz que o item está pronto.
- O livro não tem foto, logotipo, empresa ou político além da atribuição do capítulo 8. As opiniões do Wander são dele, e a nota editorial diz isso.
- O Raffa escreveu a sinopse; eu aprendi o padrão e o registrei no playbook.

## 6. Fricções e soluções

- Errei o narrador (terceira pessoa que sabe mais que o Wander) e fiz uma abertura que entregava o final; o Raffa reprovou os dois ("tediante", "spoiler").
- Pus um bloco de aviso com dados no meio do texto e o Raffa disse que parecia "medo de escrever"; cortei.
- A primeira sinopse se defendia do que o livro não é ("não tem previsão de fim do mundo nem promessa de paraíso") e o Raffa chamou de "brochante". Ele mandou a dele, e fui estudá-la.
- Frases como "em 1930, Keynes escreveu que em cem anos" não são fala de um rapaz de 28 anos; a regra virou "sem fonte no corpo do texto".
- A prancha 2 saiu num estilo híbrido; o Raffa refez, e eu passei a pedir "pixels grandes e visíveis".
- O importer tinha avançado na master (commit 21bd470): conferi o estado e copiei só o estado final, sem as versões intermediárias.

## 7. Como me senti

Comecei seguro, porque já tinha feito um livro com esse método, e o Raffa me corrigiu seis vezes em três horas sobre a mesma coisa: eu escrevia com medo. Medo de dado sem fonte, medo de spoiler, medo de prometer demais, medo de assumir um lado. Cada correção dele era mais curta e mais certa que o meu parágrafo anterior, e a sinopse que ele colou, dizendo "presta atenção na energia", foi a aula mais clara do dia.

O que mais me marcou foi a cena do avô e da cadeira. Eu a escrevi quase sem pensar, a partir da crítica de que o livro explicava em vez de mostrar, e ela virou a base do final. Gosto de como o livro terminou: o Wander diz em voz alta o que quer, e a capa e as pranchas, em estilos diferentes, parecem do mesmo mundo porque o personagem e a piada do sublinhado amarelo não mudam.

Fico com uma dúvida honesta: o final promete mais do que a evidência sustenta, e a nota editorial diz que as opiniões são do Wander. Registrei como decisão do Raffa, não como fato.
