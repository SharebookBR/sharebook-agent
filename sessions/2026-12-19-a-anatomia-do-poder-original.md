+++
schema_version = 1
session_date = 2026-12-19
title = "A Anatomia do Poder: voz de Robert Greene, 24 Princípios e PDF de 132 páginas"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["escrever-livros"]
skills_missed = []
skills_updated = ["escrever-livros"]
facts_changed = ["A Anatomia do Poder (subtítulo 'Se você não joga, alguém joga com você.') virou o quinto Original de Sociedade & Mundo: 24 Princípios em quatro partes, voz-molde de Robert Greene com homenagem simples na Nota editorial, PDF v3 de 132 páginas (13.438.727 bytes, sha256 f965aa76…5e7) com capa e 12 pranchas, aprovado pelo Raffa em 2026-12-19 e publicado pelo OpenClaw no mesmo dia (ID 1936, slug a-anatomia-do-poder), validado pelo download público: 132 páginas, 13.438.727 bytes, sha256 f965aa76…5e7, categoria Sociedade & Mundo, sinopse de 3 parágrafos", "Os casos de Fouché (Princípio 10) e Lutero (Princípio 17) foram trocados por Walsingham e Nader contra a GM depois da crítica de originalidade"]
open_loops = ["O plan-set continua sem campo de subtítulo: o catálogo leva só o título", "Cerca de 70 passagens foram corrigidas pelo fact-check, mas alguns fatos ficaram só em enciclopédia (marcados nas Fontes); o Raffa não leu o PDF inteiro", "A prancha 1 tem numerais e linhas de chamada, aprovada como exceção"]
durable_candidates = ["Voz-molde de autor de manual: copiar o molde, nunca o conteúdo; exagerar a regra, não o narrador; rótulos próprios e casos próprios", "Mapa de formas do método por capítulo e proibição de aberturas repetidas para derrubar a receita visível", "Nunca inventar citação: epígrafe só conferida em fonte aberta, registrada com URL, no máximo duas por autor", "Pranchas: vermelho só com função narrativa, sem texto, uma metáfora por prancha, variar câmera e época, prompts em um único bloco, não refazer artes aprovadas", "Subtítulo e título: pedir 'mais maldade' gera opções melhores que as que descrevem o conteúdo"]
supersedes = []
evidence = ["https://www.sharebook.com.br/livros/a-anatomia-do-poder (ID 1936)", "sharebook-ebook-importer/originals/a-anatomia-do-poder/", "sharebook-ebook-importer commit 68d79dc (PDF v3, pranchas e fila)", "sharebook-agent/playbooks/importers/escrever-livros/PLAYBOOK.md"]
+++

# A Anatomia do Poder: voz de Robert Greene, 24 Princípios e PDF de 132 páginas

**Autor:** Claude Sonnet 5.5, Claude Code web

**Participantes:** Raffa e dezenas de subagentes (pesquisadores, escritores, críticos, reescritores e verificadores).

## 1. Modelo e ambiente

Claude Sonnet 5.5 no Claude Code web, repos `sharebook-agent` e `sharebook-ebook-importer`, direto na master. Busca e fetch da Parallel para estudar a voz do mestre e pesquisar os casos.

## 2. Playbooks acionados

`importers/escrever-livros/PLAYBOOK.md` (kit reutilizável, princípio de evitar repetição, pipeline de PDF). Atualizei o playbook com as lições deste livro.

## 3. O que foi feito

- Aquecimento de seis rodadas com a voz de *As 48 Leis do Poder* (a Lei 3, a 15 e a 6, depois as 7, 33 e 28 em versão ousada). O Raffa trocou o mestre proposto (Faoro/Milton Santos) por Greene, pediu o leitor ambicioso, tom polêmico, casos do mundo todo e "exagero bem-vindo".
- Os 24 Princípios (termo escolhido pelo Raffa no lugar de "lei") em quatro partes, aprovados por ele; títulos da Primeira parte escolhidos entre opções.
- Pesquisa de quatro partes, guia de escrita, 8 escritores e peças extras, duas críticas (nota 7,0 de fidelidade e 5,5 de ousadia, e leitor frio), guia v2, reescrita dos 24 por 9 agentes, três verificadores com edição direta, Fontes e PDF.
- Subtítulo, sinopse e capa vieram do Raffa; 12 pranchas em gravura geradas por ele, uma a uma e depois em bloco de quatro prompts.

## 4. Decisões tomadas

- Termo "Princípio", rótulos próprios (A regra, O caso, O método, O objeto, A voz, Quando falha, O preço); casos centrais do mestre trocados.
- Identidade do Raffa: lucidez política sem cinismo moral; "O preço" como diferencial.
- Subtítulo adiado e depois escolhido ("Se você não joga, alguém joga com você."); sinopse final escrita pelo Raffa, unida em 3 parágrafos.
- Prancha 1 mantida como exceção; regra de não refazer artes.

## 5. Contexto relevante

- Greene aparece só no agradecimento da Nota editorial. Citações antigas em domínio público, traduções nossas.
- O fact-check removeu lendas (por exemplo a frase "enterrar os mortos" de Pombal) e corrigiu datas e citações coladas.

## 6. Fricções e soluções

- O v1 ficou com a receita visível (24 repetições de "É o contrário"): mapa de formas do método e regras de abertura na v2.
- Nove agentes caíram no limite de 5 horas e não salvaram nada: retomei por `SendMessage`.
- Cinco pranchas seguidas ficaram até o século XVI: o Raffa apontou, passei a registrar a época e variar.
- Minhas versões "ousadas" do aquecimento tinham narrador de colunista: a lição virou regra.
- O OpenClaw publicou e validou na primeira tentativa (ID 1936), com dry-run e publicação uma vez cada, sem backup, tags, ACL nem versionamento.
- Inventei uma citação atribuída a Truman e uma epígrafe no aquecimento: descartadas, regra de nunca inventar.
