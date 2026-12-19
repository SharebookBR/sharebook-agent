# Create Book

Playbook para transformar um manuscrito em livro apresentável dentro do Sharebook: texto consolidado, capa boa de verdade, edição HTML/CSS elegante e PDF final limpo.

Use este playbook quando a tarefa for criar, diagramar ou fechar um livro digital a partir de material bruto em Markdown, texto corrido ou capítulos soltos.

## Objetivo

Sair com um pacote editorial minimamente publicável:

- manuscrito consolidado
- capa oficial
- HTML do livro
- PDF final
- prompts e artefatos relevantes organizados em `assets/`

## Regra central

Livro bonito não é lugar para improviso técnico feio.

Se houver conflito entre automação total e qualidade visual/editorial, escolher qualidade visual/editorial.

## Fluxo oficial

### 1. Consolidar o texto primeiro

Antes de pensar em PDF, garantir que o manuscrito já existe em um arquivo mestre único.

Formato saudável:

- `nome-do-livro-manuscrito-v1.md`

Regras:

- não diagramar capítulos ainda fragmentados sem costura editorial
- resolver repetição, tom e progressão antes da etapa visual
- PDF não corrige texto frouxo

### 2. Organizar uma pasta de assets

Criar uma pasta simples e previsível:

- `sharebook-ebook-importer/originals/<livro>/assets/` (no `sharebook-agent` fica só o playbook, nunca o artefato)

Tudo visual relevante deve cair ali:

- capa final
- prompts de capa
- imagens auxiliares aprovadas

Artefatos legados de missões antigas (os PDFs de *Cloud para Devs* v1 a v8, o de *Introdução a Redes Neurais* e as capas) foram **removidos em 2026-10-31**: já estavam publicados, o fluxo daquela época era embrionário e o harness não é depósito de artefatos. Recuperáveis no histórico do git até o commit `26e2e76` (por exemplo, `git show 26e2e76:playbooks/importers/escrever-livros/cloud-para-devs-book-v8.pdf`), e as versões publicadas estão no Sharebook. Obra nova vive em `sharebook-ebook-importer/originals/<livro>/`, nunca aqui.

Evitar espalhar artefatos por raiz, `tmp` eterno ou pastas inventadas no impulso.

### 3. Capa: usar ChatGPT web como fluxo premium

Decisão consolidada deste playbook:

- quando a capa precisar de qualidade real de vitrine, preferir ChatGPT web
- o agente escreve o prompt
- Raffa faz o meio de campo no ChatGPT web
- a imagem final volta para `assets/`

Motivo:

- na prática, a qualidade visual da capa no ChatGPT web ficou superior ao pipeline cru local da API
- insistir na rota mais fraca só porque é mais automática é burrice operacional

Fluxo recomendado:

1. Definir direção visual concreta.
2. Escrever `cover-prompt.txt`.
3. Pedir para Raffa gerar no ChatGPT web.
4. Salvar a capa final em `assets/`.
5. Tratar esse arquivo como source of truth.

Nome saudável:

- `nome-do-livro-capa.png`

### 4. Infográficos e diagramas: default é não usar

Regra consolidada:

- não usar infográficos só porque “ficaria bonito”
- se a peça visual não estiver didaticamente impecável, ela vira passivo de reputação
- livro introdutório com infográfico errado pega mal para a marca

Heurística:

- esquema técnico seco pode existir
- infográfico “bonito” gerado por IA costuma errar em texto, lógica ou consistência
- melhor sem infográfico do que com infográfico bonito e torto

Default saudável:

- livro sai sem infográficos
- só incluir se houver revisão humana pesada e confiança real na correção

### 5. Edição do livro: HTML/CSS antes de PDF

O fluxo saudável para o miolo é:

- Markdown consolidado → HTML/CSS bonito → PDF

Motivo:

- dá controle fino de tipografia, espaçamento, paginação e capa
- permite iterar rápido
- é muito mais amigável do que depender de toolchain pesada tipo LaTeX para este contexto

Padrão visual que funcionou bem:

- formato de página A5
- capa em página própria
- folha de rosto simples
- tipografia clássica para o corpo
- hierarquia limpa de títulos
- muito respiro

### 6. Gerar o PDF com Chrome headless

Fluxo consolidado:

- gerar um HTML final
- imprimir para PDF usando Chrome headless

Mas existe uma armadilha:

- o comando simples de `--print-to-pdf` pode inserir header/footer automático com caminho local e paginação feia

Regra:

- preferir gerar PDF via DevTools do Chrome com `displayHeaderFooter: false`
- não confiar só em flags de CLI se o rodapé lixo continuar aparecendo

Rota operacional recomendada no `sharebook-agent`:

```powershell
node playbooks/importers/escrever-livros/scripts/print_pdf_devtools.mjs `
  C:\Repos\SHAREBOOK\sharebook-agent\playbooks\importers\escrever-livros\<livro>-book.html `
  C:\Repos\SHAREBOOK\sharebook-agent\playbooks\importers\escrever-livros\<livro>-book-vX.pdf
```

Checklist pós-geração (rápido):

- validar que o PDF não contém `file:///` no texto extraído (`pdftotext ... | grep file:///`)
- abrir páginas de início/meio/fim para confirmar ausência de header/footer automático

### 6.1 Hardening de layout (lições aprendidas em produção)

Se não quiser perder tempo em ciclos de teste, já começar com estas regras:

- **Nunca deixar markdown cru no HTML final** (`**texto**`, `#`, etc.).
  - Antes de gerar PDF, garantir que o HTML não tem `**` residual.
- **Não usar `vh` em blocos principais de páginas impressas** (`min-height: 95vh`, etc.).
  - Em print/PDF isso costuma gerar página fantasma ou overflow imprevisível.
- **Capa com limite de altura real para A5**:
  - usar `body { margin: 0; }`
  - e na imagem: `max-height` compatível com a área útil (ex.: ~`172mm`), `max-width: 100%`.
- **Quebra de página explícita e simples**:
  - capa com `page-break-after: always`
  - folha de rosto/sumário sem combinações agressivas de `break-before/after` em cascata.
- **Evitar fundo/borda no container que quebra página inteira**.
  - Preferir um `div` interno (card) para fundo cinza/borda, evitando “vazamento visual” entre páginas.
- **Validação mínima obrigatória antes de upload**:
  1. thumbnail: capa aparece na página 1 (sem página em branco inicial)
  2. início do miolo: sem marcadores editoriais acidentais
  3. trecho de transição de página: sem fundo vazando

Se algum desses itens falhar, corrigir HTML/CSS antes de cadastrar em produção.

### 7. Validar o PDF como produto, não só como arquivo

Checklist mínimo:

- capa correta
- folha de rosto correta
- sem header/footer automático do navegador
- tipografia agradável
- margens coerentes
- capítulos começando em páginas limpas
- nada visualmente quebrado no rodapé
- PDF gostoso de ler, não só tecnicamente gerado

## Linha Sharebook Originals: pipeline de referência (2026-09-27)

Projeto de referência: **`sharebook-ebook-importer/originals/bruxa-por-acaso/`** (rom-com YA, 9 capítulos + epílogo, ~20 mil palavras, capa + 6 ilustrações). Para livro novo, copiar `build_book.py`, `print_pdf.mjs` e `book.css` de lá e ajustar título, `PLATES` e textos institucionais.

> **Os artefatos dos Originals NÃO moram mais nesta playbook.** Decisão do Raffa em 2026-10-01:
> guardar livro dentro do playbook misturava instrução com artefato e punha ~77 MB de PNG no
> repo de playbooks e memória. Texto, capa, ilustrações, scripts e PDFs agora ficam em
> **`sharebook-ebook-importer/originals/<livro>/`**, ao lado de `translation_jobs/`, que é
> onde os livros traduzidos já viviam. Este playbook segue sendo a fonte do **processo**.
> Layout e comando de build: `originals/README.md`.

- **Texto:** um arquivo por capítulo em `chapters/NN.md` (`## Capítulo N — Título`), manuscrito consolidado gerado a partir deles. Rascunho do Raffa é ponto de partida: pode reescrever e expandir livremente mirando o público-alvo, preservando as cenas-chave que ele já ilustrou ou pretende ilustrar.
- **Miolo:** preset 4:5 da `sharebook-pdf-typesetting` (512x640 pt, Liberation Serif 12/17.2). O Chromium do Claude Code web não hifeniza pt-BR (dicionário bloqueado pelo proxy): o build insere `&shy;` com `pyphen` (`left=3, right=3`).
- **Capa e ilustrações não passam pelo Chromium.** Página sem margem (`@page` nomeada) no meio do fluxo faz o Chromium encolher o documento inteiro (bug visto: 87 → 53 páginas com letra minúscula). O build imprime só o texto e insere as imagens com PyMuPDF depois: capa na página 1, cada ilustração antes da abertura do capítulo (localizada pelo rótulo `CAPÍTULO N`). As imagens entram recomprimidas em JPEG q85: PNG de IA tem ~4 MB por página e já levou um livro a 42,8 MB (limite de envio no chat é 30 MB; com JPEG, 7,7 MB).
- **Crédito de IA é permitido** (decisão do Raffa, 2026-12-07, que revoga o veto de 2026-10-29): não há problema em declarar o apoio de IA, com franqueza ("falar a verdade"). O padrão dos Originals é uma frase na **nota editorial** ("escrito com apoio de inteligência artificial, sob direção, revisão e aprovação da equipe do Sharebook; as ilustrações também"), e a declaração também pode ir na folha de rosto se a obra pedir. Legenda de IA em cada prancha continua desnecessária: a declaração geral cobre as ilustrações. Edição ilustrada de obra de terceiros (`illustrated-edition`) mantém a legenda própria.
- **Selo:** folha de rosto usa `product-ux/cover-direction/assets/sharebook-originals-seal.png` (tem fundo preto quadrado; recortar com `clip-path: circle(47%)`).
- **Capa e ilustrações:** o Raffa gera numa IA de imagem com referência visual das artes anteriores. O agente entrega prompts de cena curtos com "mesmo estilo, mesma paleta e mesmos personagens das ilustrações anteriores". Ele prefere liberdade artística: ilustração não precisa ser fiel ao texto em figurino e detalhes, então não propor ajustar texto nem refazer arte por isso.
- **Publicação (decisão do Raffa, 2026-10-31): quem publica é o importer, fonte da verdade única.** O harness não publica e não deve ter script que publique. Os seis Originals Vida Real são itens da source `vida_bem_estar_2026` (`sharebook-ebook-importer/sources/vida_bem_estar_2026/queue.md`, status `waiting_editorial`). Fluxo, conforme o `README.md` do importer: `final-artifact-set` (PDF e capa finais do projeto em `originals/<livro>/`), `plan-set` (categoria-folha, sinopse, título, autor e `cover-final.*` em `editorial/pos<ID>/`) e `publish-once --id <ID>`, que cria, aprova e marca o item. Nunca `triage-once` nem `status-set` à mão. A sinopse segue a `voice-glossary` (exatamente 3 parágrafos). O OpenClaw executa os comandos; o prompt para ele cita o importer, não um script do harness.
- **Histórico:** os vols. 01 a 03 foram publicados antes desta decisão, com `sharebook_prod_book.py create` do harness. Verificado pelo OpenClaw em 2026-10-31: os três itens estão `done` no importer e existem no catálogo, sem necessidade de `publish-reconcile`. O vol. 04 foi o primeiro publicado pelo importer (item #1891), com `final-artifact-set`, `plan-set` e `publish-once --id`, e validado pelo download público.
- **Armadilhas de publicação (relatadas pelo OpenClaw, 27/09, ainda valem como cuidados):**
  - Sempre validar pelo **download público** (`GET /api/Book/DownloadEBook/<slug>`: páginas, primeira e segunda página, sha256), nunca só pelo retorno do comando. Antes, no script antigo do harness, `update --pdf-path` respondia "Livro alterado com sucesso!" sem trocar o PDF (`BookService.UpdateAsync` ignora `PdfBytes`).
  - `--synopsis-file` com process substitution (`<(...)`) grava sinopse vazia. Usar arquivo real.
  - Categoria dos Originals de bruxa: **Bruxas & Magia** (decisão do Raffa), não Amor nem Fantasia genérica. Vida Real: **Vida & Bem-estar**.
  - Nos prompts para o OpenClaw, dizer "execute pelo importer, valide pelo download público, se não bater investigue e relate", em vez de presumir que o comando faz o que o nome promete.

### Onde estão os livros da linha

| Livro | Caminho | Estado |
|---|---|---|
| Bruxa por Acaso & o Galã de Milhões | `sharebook-ebook-importer/originals/bruxa-por-acaso/` | publicado |
| Lumi, a Bruxinha | `sharebook-ebook-importer/originals/lumi-a-bruxinha/` | publicado |
| Promessa de Dez Verões | `sharebook-ebook-importer/originals/promessa-de-dez-veroes/` | publicado |
| Cansado de Estar Cansado (Vida Real 01) | `sharebook-ebook-importer/originals/cansado-de-estar-cansado/` | publicado |
| Sua Mente Não Desliga (Vida Real 02) | `sharebook-ebook-importer/originals/sua-mente-nao-desliga/` | publicado (item `done` no importer) |
| O Direito de Descansar (Vida Real 03) | `sharebook-ebook-importer/originals/o-direito-de-descansar/` | publicado (item `done` no importer) |
| Depois dos 40 (Vida Real 04) | `sharebook-ebook-importer/originals/depois-dos-40/` | publicado pelo importer em 2026-10-31 (item #1891, PDF v4, 59 páginas); falta revisão de profissional |
| Dormir Bem Outra Vez (Vida Real 05) | `sharebook-ebook-importer/originals/dormir-bem-outra-vez/` | publicado pelo importer (PDF v2, 44 páginas, capa e 8 pranchas a lápis de cor); download público conferido em 2026-11-04 (sha256 igual ao local) |
| Amor, Sexo e Felicidade (Vida Real 06) | `sharebook-ebook-importer/originals/amor-sexo-e-felicidade/` | publicado pelo importer (PDF v2, 42 páginas, capa e 8 pranchas em guache); download público conferido em 2026-11-04 (sha256 igual ao local). Fecha a série |

O selo da folha de rosto é um só para todos, em `originals/_shared/`. Antes cada build o
alcançava por `../../../product-ux/cover-direction/assets/`, caminho que **não sobrevive à
mudança de repo** — foi a única dependência cruzada da migração.

## Linha Vida Real: livros de divulgação (não ficção)

Série de seis livros pequenos (30–60 páginas) sobre assuntos que ocupam muito espaço na vida.
Plano e voz: `sharebook-ebook-importer/originals/_curadoria/vida-e-bem-estar-2026-10/biblia-editorial-sharebook-originals-vida-real.md`.
Referência de projeto pronto: `originals/cansado-de-estar-cansado/` (vol. 01, publicado). Contexto da source e da fila:
`sharebook-ebook-importer/sources/vida_bem_estar_2026/` (`README.md`, `editorial_prompt.md`). Estes livros não passam por
`triage-once`: a triagem é humana, e só entram na fila de publicação depois de manuscrito, capa e PDF reais.

### Antes de escrever: o que ler (e como se trabalha)

- **Ler, nesta ordem:** esta seção; a bíblia editorial da série; `product-ux/voice-glossary` (sinopse); `importers/sharebook-pdf-typesetting` (miolo); `product-ux/art-director` (assets canônicos, entre eles a página institucional de Originals); `product-ux/cover-direction` (capa e selo). No vol. 02 só este playbook foi lido, e o PDF saiu sem a página institucional canônica até o Raffa avisar. Não repetir.
- **Autonomia (Raffa, 2026-10-28):** aprovada a página de posição, o agente decide e avança sozinho até o PDF v1, sem pedir aprovação de cada etapa. Volta ao Raffa com o PDF, o relato e as pendências que só ele resolve (capa e publicação).
- **Posição editorial obrigatória** (Raffa, vol. 02, vale para todos os livros): escolher **uma definição operacional por termo central, dizê-la uma vez e conduzir o livro por ela**. Quando há desacordo real na literatura ou na prática, avaliar a evidência, escolher o lado que o livro defende e escrever a partir dele. Nada de parágrafo que abre com "alguns definem assim, outros assado" nem de justificativa repetida. Controvérsia só entra se mudar materialmente a conclusão, e então vai breve, para a nota editorial ou as fontes. A página de posição declara a **aposta** do livro numa frase.

### Fluxo (ordem importa)

1. **Página de posição, antes de qualquer rascunho** (modelo abaixo). O Raffa e o GPT web aprovam. Sem ela, o livro sai hesitante.
2. **Verificar só o que é dado** (seção seguinte): número, estudo, diretriz, afirmação de saúde que muda conduta. Senso comum, observação de vida e opinião do livro não precisam de fonte e dão identidade ao texto. Citar de memória um dado ou estudo continua proibido.
3. **Redigir em `chapters/NN.md`:** `00` abertura, `01..N` capítulos (`## Capítulo N — Título`), penúltimo fechamento, último nota editorial.
4. **`references.md`** é a única lista de fontes e já nasce em formato de leitor (título, DOI/link, ano, data de acesso). O manuscrito a anexa.
5. **`build_manuscript.py`** (copiar do vol. 01): monta o manuscrito v1, recusa montar se faltar capítulo ou fontes. Nunca editar o manuscrito à mão.
6. **`revisao-factual-vN.md`:** cada afirmação-chave ↔ fonte ↔ como foi verificada ↔ o que não foi conferido. É a trilha de auditoria factual do livro.
7. **Sinopse** em modo clique (`product-ux/voice-glossary`, 3 parágrafos, "livro digital", "você"). Só fatos que estão no livro.
   - **Padrão de sinopse do Raffa (2026-12-07, de *O Mundo Depois do Trabalho*):** quando ele fornecer a sinopse, usá-la **verbatim** (a pergunta de abertura entra colada ao primeiro parágrafo no arquivo do catálogo, para manter exatamente 3 parágrafos). O que a faz funcionar, para escrever as próximas: abrir com o medo ou o desejo do leitor em pergunta direta; o dado como cena (idade, horas, dias); paralelismo que comprime a tese em duas batidas; uma pergunta sem resposta; segundo parágrafo que sobe de nível e vira uma contradição do nosso tempo; um "e se" que inverte o medo em ambição; fecho em verbos de ação (encarar, questionar, ousar torcer), sem ressalva; **nunca falar da forma do livro** (formatos, personagens secundários, humor) nem se defender do que o livro não é.
8. **Capa, PDF, categoria-folha** pelo fluxo normal deste playbook.
9. Commit só da pasta do livro, na `master` do importer, com o hash no relato final.

### Página de posição (uma página, por volume)

- **Tese em uma frase.** O que este livro afirma que o leitor não sabia ou não dizia.
- **Definições assumidas** (3 ou 4 termos centrais). Cada uma escrita como afirmação, uma vez. Se há controvérsia, a posição do livro fica clara e a controvérsia ocupa no máximo uma frase.
- **Linha do argumento:** o fio que liga os capítulos, uma ideia memorável por capítulo, e o que cada capítulo *não* repete dos outros volumes.
- **Exemplos concretos previstos** por capítulo (cena, número, caso composto).
- **Fora do livro, de propósito.**
- **Onde mora a orientação de ajuda profissional** (um lugar só) e quais sinais específicos entram nela.
- **Riscos de saúde, se houver, que mudam conduta** (ex.: um sinal de alarme real), listados à parte e ditos uma vez.

### Verificação de fontes (o que funcionou e as armadilhas)

- **Escopo (Raffa, 2026-10-30: "não estamos criando uma tese científica").** A verificação vale para o que é dado: números, estudos, diretrizes, doses, rastreamentos, sinais de alarme. Senso comum, observação cotidiana, humor, cena e posição do livro entram sem fonte, ditos como o que são ("observação do livro:" só quando houver risco de passar por dado). Não encher o texto de citações para se proteger, e não cortar uma boa frase por não ter DOI. Quando um dado sustenta a tese de um capítulo, vale a fonte; quando só enfeita, vale a frase.

- **Metadados:** conferir DOI, autores, ano, volume e páginas no Crossref (`https://api.crossref.org/works/<doi>`). Pegou erro de sobrenome no vol. 01.
- **Conteúdo de estudos:** ler o resumo no PubMed (`esearch` com `<doi>[AID]` e `efetch`). Citar só o que o resumo diz (n, efeito, intervalo). Estudos de ciências sociais podem não estar no PubMed: ler a página do periódico.
- **Páginas institucionais** (OMS, NICE, IBGE, CDC): ler a página, não o resumo do buscador. Anotar a data de acesso.
- **Ambiente claude-code-web:** `bvsms.saude.gov.br` dá 503 (F5) e `educapes.capes.gov.br` derruba a conexão; para esses, o fetcher da Parallel funciona (cache). `cks.nice.org.uk` devolve 403 a `curl`. Não falsificar user-agent: o classificador bloqueia, mesmo com autorização verbal.
- **Tabela de verificado x não conferido** no `revisao-factual-vN.md`. O que é conhecimento geral e não foi aberto na fonte vai para a lista "não conferido" e não é afirmado com ar de certeza.
- **Limite de evidência:** uma frase, no ponto em que ela muda a conclusão (ex.: "pesquisa qualitativa, amostra pequena").

### PDF v1 de livro de divulgação (o que o vol. 02 estabeleceu)

- **Base do build:** copiar `build_book.py`, `book.css` e `print_pdf.mjs` de `originals/sua-mente-nao-desliga/` (não do `bruxa-por-acaso`, que é de ficção ilustrada). Ele já trata `###`, citações, listas e as fontes impressas ao final, sem pranchas. Ajustar `TITULO`, `PERGUNTA`, `SLUG`, os textos da página de créditos e o volume.
- **Ordem das páginas:** capa (entra quando existir, `assets/<slug>-capa.png`), **página institucional canônica de Originals** (`product-ux/art-director/assets/sharebook-originals-page-02.jpg`, copiada para `originals/_shared/`), folha de rosto, créditos e disclaimer, sumário, capítulos, fontes. A capa é inserida por último na posição 0 e a página 02 fica logo depois; sem capa, o build avisa em `PENDENTE` e gera o PDF mesmo assim.
- **Ambiente claude-code-web:** podem faltar `markdown`, `pymupdf` e `pyphen` (`pip install markdown pymupdf pyphen`). O Chromium fica em `/opt/pw-browsers/chromium-*/chrome-linux64/chrome` e o `print_pdf.mjs` o procura por `CHROME_BIN`. As fontes impressas não são hifenizadas (URL e DOI quebram com `overflow-wrap: anywhere`).
- **Validação antes de entregar:** `pdfinfo` (páginas, 512 x 640 pt), `pdfimages -list` (página institucional, selo e, se houver, capa), amostras renderizadas do começo, do meio e do fim, capítulos em página nova, nenhum `**` cru. Conferir que a página 02 é a institucional canônica.
- **Fontes no ambiente:** a E-utilities do PubMed devolve 429 se as chamadas forem seguidas: pausar alguns segundos entre elas. Artigo fora do PubMed: o buscador da Parallel traz o resumo e a definição. Nome de pesquisador só por sobrenome quando o primeiro nome não está verificado na fonte. **Fonte candidata cujo conteúdo não foi conferido sai do livro**; não fica como "a verificar".
- **Tamanho de referência:** o vol. 02 saiu com ~7.400 palavras de corpo e 34 páginas (piso da faixa de 30 a 60). A bíblia estimava 44. Se ficar curto, aprofundar com conteúdo que avança, não com repetição.

### Ilustrações em livro de divulgação (o que o vol. 02 estabeleceu)

- **Sete pranchas, uma de cada vez:** o agente propõe a ideia da prancha e o prompt, o Raffa gera numa IA de imagem, devolve a imagem e o agente valida e salva antes de planejar a próxima. Plano e estado em `assets/plates.md`; arquivos `ilus-NN-<tema>.png`, commit a cada prancha aprovada.
- **Personagens com nome** antes da prancha 1 (ficha em `plates.md`: idade, cabelo, roupa, expressão padrão). Os prompts passam a citar os nomes e anexam a capa e as pranchas anteriores como referência. Isso resolveu a consistência.
- **Personagem recorrente nomeado e função visual estável:** quando o livro é construído em torno de conflito ou contraste, escolher um personagem recorrente (por exemplo, o árbitro) e ligar cada cena à ideia central do capítulo. Isso dá continuidade às pranchas sem transformar a ilustração em repetição.
- **Sem texto dentro da imagem** (a IA erra palavra pequena): só ícones e símbolos. Se vier texto errado, regenerar sem texto.
- **Uma ideia por capítulo, composições diferentes** (reunião, cama, close de mesa, sofá, colina, cozinha, porta de casa); o motivo recorrente (a nuvem de pensamentos) é o selo da série, não a composição.
- **Arco de tom:** a curva sobe até o pico no meio do livro e as últimas pranchas são positivas, com final feliz (pedido do Raffa).
- **Originals não levam legenda "ilustração criada com IA"** (decisão do Raffa, 2026-10-29: não há risco de confundir com obra clássica). A legenda segue valendo nas edições ilustradas de domínio público.
- **No PDF:** prancha em página inteira antes de cada abertura, inserida com PyMuPDF depois do Chromium (`PLATES` no `build_book.py`); capa por último, na posição 0. Na validação, `pdfimages -list` deve listar capa, página institucional, selo e as N pranchas.

#### Direção de arte: uma cena, uma piada, três segundos (Raffa, vol. 04, 2026-10-30)

Vale para todo livro ilustrado da linha. Prancha que precisa ser explicada ao leitor é prancha mal dirigida.

- **Regra principal:** cada ilustração comunica uma ideia em cerca de três segundos, sem que o leitor tenha lido o capítulo. Se a piada depende de explicação, repensar a cena antes de gerar.
- **Avaliação obrigatória antes de escrever o prompt** (cinco linhas, no chat): *Mensagem* (o que comunica), *Piada visual* (o que faz rir de imediato), *Composição* (onde o olhar pousa primeiro), *Personagens* (quem realmente precisa estar), *Teste dos três segundos* (quem não leu o capítulo entende?).
- **Simplificar radicalmente.** Dois personagens com uma interação clara valem mais que cinco fazendo coisas diferentes. Personagem secundário só entra se contribuir diretamente para a piada. Uma prancha não precisa representar todos os conceitos do capítulo.
- **Metáfora visual completa ou nenhuma.** Se a prancha mostra só uma pessoa fazendo algo dentro de um cenário, a metáfora não aconteceu. Mostrar os dois lados do paralelo (ex.: o protagonista e um carro, ambos na mesma revisão).
- **O protagonista é o recurso de humor:** impassível, nunca faz careta nem gesticula. O mundo ao redor é que é ridículo; quanto mais sério ele fica diante do absurdo, maior o efeito. Ele nunca percebe que é parte da piada.
- **Hierarquia da composição:** (1) a situação engraçada, (2) a reação do protagonista, (3) o contexto necessário, (4) detalhes só quando acrescentam. Riqueza visual não pode competir com a ideia central.
- **Personagem recorrente (ex.: a gata) não precisa ter função narrativa em toda cena.** Às vezes basta dormir e ignorar o caos.
- **Texto na imagem:** só quando autorizado e essencial à piada (ex.: o rótulo do pote de gel do vol. 04).
- **Texto e prancha conversam (Raffa, vol. 04):** a última frase de um capítulo pode passar a vez para a prancha seguinte. A abertura do vol. 04 termina com "Vamos ao contrato." e a página seguinte é o contrato gigante escorrendo pelo chão. Ao escrever o fecho, olhar a prancha que vem depois.
- **O que funcionou no vol. 04:** o joelho chorando na perna impassível; o vendedor de gel ignorado. **O que não funcionou:** a oficina com médica, cartas e vilões ao mesmo tempo.

### Lições do vol. 01 (feedback do Raffa, 2026-10-27)

O texto saiu rigoroso e **medroso**. Dois sintomas concretos, a evitar nos próximos:

1. **Não definir duas vezes, não fugir da definição.** O vol. 01 definiu burnout no cap. 1, voltou a ele no cap. 4 ("esta é a hora de voltar à palavra") e nas duas vezes terminou em "a fronteira é frágil / depende". O leitor sai sem saber. Regra: **cada termo central é definido uma vez, no lugar certo, com posição.** Exemplo bom: "Burnout, neste livro, é o da OMS: esgotamento por estresse crônico de trabalho. O resto é exaustão." A discussão acadêmica cabe numa frase ou numa nota de fim, não numa seção.
2. **Ajuda profissional repetida.** Apareceu ~8 vezes (abertura, três vezes no cap. 1, caps. 3, 5, 6, fechamento, nota). Fica chato e infantiliza. Regra: **um lugar** (uma seção concreta "Quando procurar ajuda", com sinais específicos) **+ o contato de crise** (CVV 188) onde o tema pedir. Fora dele, zero lembrete. Exceção: risco específico que muda a conduta do capítulo, dito uma vez, de forma concreta ("se os sintomas pioram depois do esforço, esse conselho não vale para você").
3. **Meta-hedges proibidos:** "sem alarmismo", "com cautela", "com honestidade", "vale lembrar", "é importante ressaltar", "convém notar", "cabe uma ressalva". Se a ressalva é real, ela já está dentro da frase. Se não está, a frase não precisava dela.
4. **Posição antes de cuidado.** O texto toma partido primeiro e só depois qualifica, quando a qualificação muda o que o leitor faz. Ordem proibida: ressalva → ressalva → afirmação tímida.
5. **Concretude.** Cada capítulo assume uma ideia, um dado e um exemplo e fica com eles. Preferir o número ao adjetivo, a cena à categoria, "faça X" a "pode ser útil considerar X".
6. **Repetição estrutural.** Se um capítulo "retoma" o anterior, ele só pode retomar para *avançar*, nunca para refazer.

### Teste da versão confiante (nome do Raffa, 2026-10-29)

Ao revisar, reescreva cada seção que hesita **como se tivesse certeza** e compare com a original. A comparação mostra onde o texto estava com medo. Três movimentos:

1. **Afirmar na primeira ou na segunda frase.** A definição ou a tese vem antes de qualquer contexto.
2. **Dar um critério de decisão que o leitor possa aplicar** (regra, teste, pergunta), antes de qualquer ressalva. Exemplo: "três marcas, um contexto".
3. **Cortar a frase de desconfiança sem fonte.** Se a dúvida não está numa fonte e não muda o que o leitor faz, sai. Exemplo cortado: "um questionário de internet não o confirma".

Se a versão confiante não distorce a evidência, ela **substitui** a original. Se distorce, fica o que a evidência sustenta, dito com a mesma firmeza. Exemplo de referência (burnout, vol. 01): a v1 definia a palavra duas vezes e terminava em "conceitualmente frágil" e "depende"; a versão confiante diz que burnout é o que a OMS define (três dimensões, contexto de trabalho), que quem está exausto sem as três marcas está esgotado, e que o termo não vale fora do trabalho. A discussão com a depressão fica numa frase na nota editorial.

### Contra o molde: cada livro com forma própria (Raffa, 2026-10-29)

Os vols. 01 e 02 saíram com o mesmo esqueleto: cena, estudo com número, citação "para levar", exercício opcional e "no próximo capítulo", mais uma abertura com o mesmo bloco de combinações e a metáfora da "conta". O Raffa notou a repetição. Regras a partir do vol. 03:

- **Forma por capítulo, não por série.** Cada capítulo escolhe a forma que o assunto pede: diálogo, instruções satíricas, verbetes de dicionário, lista de decisões, carta, perguntas e respostas, cena curta, dado seco. Nem todo capítulo leva cena, estudo, citação final ou exercício.
- **Abertura enxuta, uma por livro.** As combinações ("não faz diagnóstico", "cenas ilustrativas", "exercício opcional") vão para a nota editorial. A abertura traz a cena ou o gancho, a aposta e as definições, escritos de modo diferente em cada volume.
- **Uma metáfora central por livro, sem herdar a do anterior.** Vol. 01: a conta. Vol. 02: o controle e o espaço. Vol. 03: a régua. Os próximos precisam de outra.
- **Raffa odeia disclaimer medroso (2026-10-29: "parece medo, justificando demais").** Vale para o livro inteiro, não só para a abertura:
  - **Frase-assinatura aposentada.** Nada de "Este livro não pretende ensinar você a viver..." na abertura ou no fechamento. Os vols. 01 e 02 a mantêm por decisão dele ("deixa original"); do vol. 03 em diante ela não entra.
  - **Nada de bloco de "combinações"** na abertura ("não faz diagnóstico", "as cenas são ilustrativas", "o exercício é opcional").
  - **Uma única nota editorial, curta e informativa:** o que o livro é, o que é inventado ou sátira, onde estão as fontes, e uma frase de que não substitui consulta ou tratamento. Sem seção por assunto ("Sobre os limites", "Sobre as definições", "Sobre os exemplos"...).
  - **Frases proibidas no texto, além dos meta-hedges já listados:** "este livro não substitui...", "sem pretensão de...", "cenas compostas, sem pretensão de caso real" (dentro do capítulo), "vale ressaltar que", "é preciso deixar claro", "que fique claro", "não é recomendação individual", "este é o único trecho que diz isso", "uma observação deste livro, e não um dado de pesquisa" (basta "observação do livro:").
  - **A precisão não some, muda de lugar.** O limite de um estudo entra numa oração, no ponto em que muda a conclusão, e só aí. Exemplo bom: "o alcance é limitado: são cenas de erro e de teste, e não um estudo sobre descanso".
  - **Checagem final:** `grep -n -i -E "não substitui|sem pretensão|vale ressaltar|que fique claro|é preciso deixar claro|recomendação individual" chapters/*.md` deve voltar vazio, exceto na nota editorial (uma ocorrência).
- **Exercício: no máximo um ou dois por livro**, nomeado de modo diferente em cada um (não "Um exercício opcional" em todo capítulo).
- **Fechamento com forma própria** (uma cena curta, uma lista, um parágrafo só), sem "no começo dissemos" nem "se você levar uma só ideia".
- **Tom:** humor leve é bem-vindo (ironia, sátira de si mesmo), sem exagero e sem sacrificar a precisão. Piada nunca entra no lugar de dado, e o que é sátira é declarado na nota editorial.
- **Checagem final:** contar, por livro, citações finais (`^> `), "exercício opcional", "no próximo capítulo", "leia de novo", "repare" e o substantivo da metáfora (ex.: "conta"). Valores altos repetidos entre os livros são sinal de molde.

### Âncora de voz: uma persona privada por livro (Raffa, 2026-10-30)

Cada livro ganha a sua **voz própria**, para as obras não soarem iguais. A voz é definida por uma persona **privada**, só para ancorar quem escreve. **Nunca aparece no texto**: sem nome, sem "eu" de personagem, sem elenco derivado dela. Narrador e crédito seguem "Sharebook Originals".

- **Modelo do arquivo:** `references/voz-template.md`. Criar `voz.md` antes do primeiro capítulo e atualizá-lo a cada feedback do Raffa.
- **A persona é por livro, nunca da série.** Não reaproveitar a do volume anterior nem criar uma "voz padrão". No começo de cada volume, definir a persona (idade, temperamento, humor, relação com o assunto, o que ela jamais diria) e guardá-la em `originals/<livro>/voz.md`.
- **Regra comum a todas:** posição primeiro, a piada é da voz e o dado é o dado, e nenhuma voz dá conduta de risco por bravata.
- **Teste:** se o parágrafo soa como alguém pedindo licença, reescrever como a persona diria.
- **Registradas:** vol. 04, "João Brabo": homem de 48 anos, bem-sucedido, dominante, ácido com mito e guru, supercerto, com exagero que vira humor inesperado e cede com graça quando o dado o contraria.

### Lições do vol. 04 (Raffa, 2026-10-30/31)

- **Persona e revisão de voz depois do primeiro PDF.** O texto saiu correto e sem voz. O ciclo que funcionou: o Raffa lê, aponta parágrafos concretos, o agente reescreve **só aquele parágrafo**, o Raffa reage, e cada reação vira regra em `voz.md` na hora (autorizado, sem pedir). No fim, um passe único aplica as regras ao livro todo, preservando o que o Raffa aprovou sem mudanças.
- **Fonte de vez em quando.** Citação em toda frase ("Fulano e colegas, 2020") faz o texto soar relatório e não autor. Regra: um aceno por seção, só onde carrega o argumento, dito como fala; sem n, mediana e intervalo; lista completa no fim. Isto vale como padrão dos próximos livros.
- **Primeira pessoa é decisão por livro.** O narrador pode virar um personagem (ele erra, estuda, conta o que funcionou). Quando for, as experiências dele são ficção e a nota editorial diz isso em uma frase.
- **Frase de colunista é medo disfarçado** ("só não precisa virar religião", "vale lembrar"). Troca por ordem seca ou por irritação com humor. Frase que repete o fecho sai. Piada sem explicação.
- **Tópico de risco: dizer o benefício e traçar a linha.** Em reposição hormonal, o livro pode ser firme a favor do tratamento de deficiência comprovada, com benefícios e riscos de ensaios clínicos e ordem de procurar médico. Não escreve dose, nome de produto, ciclo, nem hormônio como caminho para estética, massa ou performance (Resolução CFM 2.333/2023). Antes de escrever tema sensível de saúde, verificar diretriz e resolução vigentes, e dizer ao Raffa onde está a linha e por quê.
- **Pessoa real:** não citar influenciador pelo nome no livro; usar "a turma da musculação". Conferir o que ele diz serve de referência de debate, não de fonte do texto.
- **Pranchas: ver "Direção de arte: uma cena, uma piada, três segundos".** Gerar o texto antes das pranchas permite que a última frase do capítulo passe a vez à imagem.

### Lições dos vols. 05 e 06 (Raffa, 2026-11-01 a 11-04)

**Voz e narradora**
- **A voz pode ser um personagem com nome.** O vol. 06 abre com "Oi, meu nome é Bernadete, sou cabeleireira e hoje vou falar sobre sexo." É exceção ao padrão "persona privada, sem nome", e vale só quando o Raffa a escolhe. A persona continua sendo ancoragem, nunca elenco derivado.
- **Público específico, sem explicar o recorte.** O livro fala com quem ele fala. Nunca descreve o público, nunca pede desculpa, nunca diz o que não está no livro. "Ninguém fala assim": o modo certo é a narradora se apresentar e falar do assunto. A bíblia editorial é revisada quando o Raffa decide, e o `voz.md` guarda a decisão.
- **Critério de sucesso da voz** (vol. 06): "parece escrito por uma pessoa simples". Frases curtas, vocabulário de conversa, nada de palavra de livro nem de jargão moderno.
- **Parágrafos-modelo entram verbatim.** Os trechos que o Raffa aprova antes do livro ficar pronto (oral, dedos, anal no vol. 06) viram parte do texto sem mudar uma palavra.

**Conteúdo**
- **Histórias de pessoas reais viram causos compostos.** Ler relatos publicados serve para achar padrões. Nenhuma história identificável é reproduzida: nomes, datas e detalhes mudam, e a nota editorial diz que as personagens são inventadas. Trocar o nome não anonimiza.
- **Pouco ou nenhum dado quando o livro é de experiência** (vol. 06: só o Ligue 180 foi verificado). Verificar sempre o que muda conduta de saúde.
- **Sexo: sugestivo, nunca gráfico.** A malícia vem da confissão, da piada e da imagem, e não da anatomia. O consentimento entra pela alegria ("hoje não" é frase completa). Cuidado prático (calma, lubrificante, camisinha) dito uma vez, como piada de cuidado.
- **Rede de segurança de uma linha.** Quando o livro tira o assunto pesado de cena por decisão editorial, uma frase de saída (no vol. 06, o Ligue 180) entra por padrão, sem tocar no tom, e o Raffa decide se fica.
- **Remédio e hormônio (vol. 05):** sem nome de produto, dose ou esquema; o aviso de abstinência dito uma vez, onde cabe.

**Forma e metáfora**
- **Cada capítulo com forma própria, e a forma pode ser um documento** (vol. 05: laudo, manual, POP, ata, escala, ficha, passagem de turno) ou uma conversa (vol. 06: tabela de filme, receita, tradutor de casal, caixa de perguntas, regras, "antes e depois"). Quando todos os capítulos são "documento", a série vira molde; vale a pena avisar o Raffa.
- **Metáfora central nova por livro:** vol. 05, o turno da noite; vol. 06, a cadeira do salão.
- **Abertura numa página só**, para a última frase ficar colada na prancha: aparar palavras até caber (testado no PDF; o vol. 06 precisou de várias rodadas).

**Pranchas**
- **Quem gera a capa decide o cânone.** O Raffa gerou a capa direto (sem fichas de personagem) nos dois livros; a capa aprovada vira a referência canônica da protagonista e do estilo, e o `plates.md` registra o cânone visual.
- **Traço-assinatura da protagonista sai só na última prancha** (vol. 05: capacete, colete e prancheta; o vol. 04 tinha os óculos escuros).
- **Plano de prancha sem piada é refeito.** O agente propõe a ideia com a avaliação de cinco linhas, e a ideia muda quando a piada é fraca (a escada iluminada virou escada com buraco; a "leitora no espelho" cedeu ao beijo no vol. 06).
- **Frase-ponte:** a última frase de cada capítulo passa a vez para a prancha seguinte; o agente propõe e aplica a linha ao aprovar o plano.
- **Marca real em imagem é aviso.** A revista "NOVA" na capa do vol. 06 foi apontada ao Raffa; nas pranchas, revista sem letra nenhuma.
- **Mapeamento das pranchas no build:** `PLATES` usa o **número do arquivo** do capítulo (a prancha entra antes da abertura dele). Um fechamento deslocado muda o mapeamento: conferir a ordem das páginas no PDF antes de entregar.
- **Expansão por âncora exige releitura integral:** inserções ou patches localizados podem duplicar parágrafos e deslocar blocos. Depois de cada rodada de expansão, reler o capítulo inteiro e conferir a ordem, não apenas a âncora editada.
- **Estilos já usados:** aquarela (01 e 02), cartum (03), graphic novel quente (04), lápis de cor azul-noite (05), cartaz de salão dos anos 80 em guache e colagem (06). O próximo precisa ser outro.

**Publicação**
- Vols. 05 e 06 foram publicados pelo importer com o prompt-modelo (source `vida_bem_estar_2026`, `final-artifact-set --included-plates N`, `plan-set`, `publish-once --dry-run` e depois real, validação pelo download público: páginas, primeira e segunda página, tamanho e sha256). O agente pode conferir o download público depois, mas **o endpoint pode devolver 429**: tentar de novo após uma pausa.
- **Crítica independente antes da publicação:** para um Original com dados, promessa editorial ou estrutura nova, um crítico/subagente sem o contexto da construção deve receber o artefato completo e procurar duplicações, números que não fecham e promessas não cumpridas. O autor deve corrigir o texto e reler os capítulos afetados; o relato do crítico não substitui a inspeção do arquivo.

### Lições de *Quem Pensa por Você?* (Raffa, 2026-12-08 a 12-11)

**Personagem é âncora, não vitrine**
- **O nome da personagem não vai para título, subtítulo, capa nem sinopse.** O Raffa: "Ela é apenas uma ferramenta pra ancorar a gente na escrita." A sinopse fala com o leitor (segunda pessoa, "a gente"), a cena de abertura acontece com ele, e a narradora fica no miolo.
- **Senso comum antes de ciência.** O livro é a opinião da narradora, formada pelo que ela vê e pelo que lê de gente comum na internet. Cada capítulo traz de dois a quatro **relatos de gente comum, inventados**, no tom torto e vivo de quem escreve rápido (sem acento, sem rima de ideia, com gíria, um banal e um que discorda dela). Nunca copiar post real; a nota editorial diz que são inventados.
- **Dado só confirma o relato:** no máximo um por capítulo, dito por uma pessoa da cena (o menino do sábado, a cliente professora), nunca "li que" solto. Capítulo sem número é bem-vindo. Estudo que contraria a vivência da narradora fica fora do corpo e entra na nota editorial como o outro lado.

**Estrutura e tom**
- **Receita repetida é o primeiro defeito.** Dois leitores sem contexto acharam o mesmo ensaio contado oito vezes (objeto da forma, três itens em citação, "fui ver se era a única", relatos, "li que", dono da banca, filha, frase final). Quebrar de propósito: capítulo sem a filha, outro sem o coadjuvante da esquina, outro sem lista, finais em corte seco, sem moral.
- **Coadjuvante tem desejo e erro, não função.** A filha mente sobre o celular e cobra a mãe com raiva; o dono da banca perde freguês. Quem só dá objeção ou sentença vira aforismo.
- **Arco precisa de custo.** Recaída mostrada (volta à loja às 22h30 e fica até 23h50), duas soluções que falham antes da que funciona, final em ação mas com 29 minutos perdidos de novo. Mudança "resolvida numa sexta" é arco decretado.
- **Tiques a caçar:** "eu entendi ali", "é a coisa mais sábia que já ouvi", o animal como fecho de capítulo (máximo duas aparições no texto), meta-comentário ("não ensino isso a ninguém"), "pode discordar".
- **Críticas conflitantes se reconciliam, não se somam.** Um crítico pediu final em ordens (régua da sinopse) e o outro chamou de tom de coach: a saída foi cartaz de cinco linhas dito no balcão, dentro da cena, com custo.

**Títulos de capítulo**
- **Título que descreve o objeto da forma ("Etiqueta de preço") é desinteressante.** O título instiga curiosidade e promete o que o capítulo entrega, com foco no tema do livro. Propor três ângulos por capítulo: **A**, a cena; **B**, a tese social; **C**, a pergunta. O Raffa escolhe por capítulo e pede mais opções onde nenhuma serve (oito opções por capítulo, tiradas de frases do próprio texto). Não gastar como título a frase que fecha o livro. O objeto da forma segue como forma, sem aparecer no título.
- **Quando a forma é um termo que o leitor ama (livro de programador), o termo fica e ganha promessa:** `Termo: promessa` (Raffa, 2026-12-11, revendo *O Mundo Depois do Trabalho*). Exemplos aprovados: "Changelog v28.0: dois dias de trabalho em duas horas", "Stack trace do medo: ainda sou eu trabalhando?", "Release 2.0: A era da abundância?", "Code review: quem forma o sênior se o júnior não entra?". O termo mostra o que o capítulo é e a promessa mostra o que o leitor encontra. Abertura e fechamento podem ficar simples (o fechamento do *Mundo* fica "Commit final"). Subtítulo numérico exato só com dado verificado ou frase do próprio livro.

**Pranchas**
- **Contraste capa x miolo pode ser o conceito:** capa digital hiper-saturada (o feed) e miolo em aquarela com nanquim (a loja feita à mão). O Raffa deu liberdade de trocar o estilo interno.
- **Pranchas repetitivas é defeito do roteiro, não do gerador.** As três primeiras saíram com o mesmo enquadramento (personagem de meio corpo, no balcão, luz quente, bicho no canto). A regra passou a ser **variar câmera, escala e ambiente a cada prancha**: plano geral da rua à noite, close de mãos de cima, mapa aéreo, natureza-morta, vista de dentro. A protagonista nem sempre é o centro; a piada fixa troca de pose e lugar.
- **Prompt em bloco de código markdown, um por vez**, para o Raffa copiar. Cada prompt traz estilo, cena, personagem fixa (descrita pela capa aprovada), detalhes, piada fixa e paleta.
- **O Raffa pode trocar, acrescentar e reordenar pranchas.** Ele fez a do capítulo 8 (a escada) e escolheu um "final feliz" (o abraço) como último quadro; mandou a ilustração do cartaz para junto do Fechamento. Aceitar sem refazer o roteiro e conferir no PDF: `PLATES` com a chave `10` coloca a prancha antes da nota editorial, ou seja, depois do Fechamento.
- **Marca real em imagem é aviso** (tênis com o símbolo de uma marca na capa), e o Raffa decide.
- **Imagem do Raffa fora do roteiro:** perguntar para que ela serve antes de encaixar.

**Processo**
- **Trabalhar sempre na master, em todos os repos (decisão do Raffa, 2026-12-09).** Para trazer commits de uma branch com intermediários pesados, `cherry-pick` só os do livro, nunca merge da branch inteira.
- **Mostrar o plano de aplicação das críticas antes de reescrever** (o que aplico, o que mantenho e por quê). O Raffa responde "segue".
- **Um PDF por rodada, apagando o anterior** (v1 a v8 sem acumular no repositório).
- **Layout:** linha órfã de abertura se resolve com menos espaço sob o título do capítulo; versos de cartaz saem alinhados em `blockquote`.
- **Sumário com título longo:** a linha que quebra tem de ficar alinhada à coluna do título, não voltar para baixo do rótulo (o Raffa viu "esquisito e feio" no PDF publicado do *Mundo*). O `book.css` agora usa `.toc li { display: flex }` e `.toc-label { flex: 0 0 90pt }`; copiar esse CSS ao abrir um livro novo. A seção de fontes entra no sumário como "Fontes" (título `## Fontes`, sem o nome do livro).
- Humor e conversa fora do roteiro ("é a terceira vez que esse gato aparece") não pedem mudança; reconhecer e seguir.

### Atualizar o PDF de um Original já publicado (Raffa, 2026-12-11)

Para trocar só o arquivo (por exemplo, títulos de capítulo novos), **não precisa de banco nem de API**: basta sobrescrever o objeto direto no S3, com a mesma key.

- **O OpenClaw só tem permissão de escrita no bucket.** Ele não consegue fazer backup (download), ler tags, nem consultar versionamento. O primeiro prompt pedia tudo isso e travou; o Raffa resolveu mandando "publicar da forma mais simples possível". Não pedir backup, tags, ACL nem versionamento.
- **O backup é o git:** o PDF anterior fica na pasta do livro no importer até a troca ser validada; só então se remove. Guardar o sha256 e o tamanho do arquivo antigo no prompt serve para o OpenClaw conferir o que está no ar antes e depois.
- **Prompt enxuto:** dizer o livro (slug), o arquivo novo (caminho, páginas, bytes, sha256), "suba com a mesma key do PDF atual (`EBookPdfPath` ou o Location do redirect de `DownloadEBook`), Content-Type `application/pdf`, o método mais simples", e a validação pública pelo download (páginas, tamanho, sha256, capa na 1, página institucional na 2, títulos novos no sumário). Sem banco, sem API, sem republicar.
- A validação continua pelo download público, que gera uma URL assinada nova a cada pedido, então o cache do objeto antigo não atrapalha. Se houver CDN, o OpenClaw relata.

### Lições de *O Planeta Não É de Todos* (Raffa, 2026-12-16 a 12-17)

**Escolher um mestre e escrever com a voz dele (decisão do Raffa)**
- **Antes de escrever, estudar um autor do segmento e adotar o método dele.** O Raffa pediu foco total em Josué de Castro (*Geografia da Fome*): o livro soa como ele, atualizado para hoje, e a opinião dele é a nossa. O agradecimento na nota final é simples e caloroso (somos fãs, a obra nos inspirou), **sem aviso, sem ressalva, sem disclaimer**; o nome do autor não vai à capa nem à sinopse.
- **Engenharia reversa de aquecimento, três rodadas:** escolher o tema de três capítulos do mestre só pelo título, escrever a própria versão, ler a dele, comparar e anotar. O que errei nas três rodadas foi o que um leitor frio também aponta: tese cedo demais (ele descreve e prova antes de acusar), genérico demais (ele nomeia o prato e o número), elegante demais (imagem de corpo, não aforismo) e esqueci a exceção e o paradoxo.
- **Estudar a revolta, não só o método.** O Raffa: "não quero refutar Castro; quero parecer mais com ele; entender as crenças e a revolta". Um guia de voz de revolta (crenças centrais com frases verbatim, de onde vem a raiva, mecânica da indignação, o que ele nunca faz, como defende o pobre, frases cautelosas proibidas com substitutos fortes) vale mais que uma lista de técnicas. Concessão cedo, virada tarde em poucas palavras, **nomear o agente e nunca "todos"**, fecho seco em número ou comparação.
- **Citação do mestre:** frases curtas, verbatim, conferidas no texto, cada uma **uma vez** no livro inteiro. Não datar na edição de 1946 o que o PDF consultado (10ª ed., texto de 1960) traz; escrever "escreveu Castro" sem ano a menos que o guia marque [46✓].

**Dado honesto, sem selo**
- **Dado que contraria a tese entra e vira argumento** (o arroz já estava caro antes da enchente; a enchente do RS atingiu todas as classes; 78,5% de brancos era só a linha de base do estado). O livro concede o que os dados dizem **sem anunciar que está sendo honesto**: "a honestidade manda", "não afirmamos" e "o dado diz contra nós" viraram tique em todos os capítulos da v1 e foram cortados na v2.
- **Verificação de fatos da v2 com permissão para corrigir** pegou 58 problemas em 194 afirmações, entre eles "800 famílias" (que era meta de programa), um subsídio mal classificado e "mais da metade" para 47%. Cálculos próprios são refeitos e atribuídos aos autores. Nome de instituto, ONG ou empresa fica na lista de fontes do fim, não no corpo.

**Orquestração com subagentes (e seus custos)**
- Fluxo que funcionou: pesquisadores por capítulo (dossiê verificado, incluindo dados contrários) → um guia único de escrita → escritores em paralelo, cada um com a **abertura própria** do capítulo (receita repetida é o primeiro defeito) → três críticos sem contexto (**um deles especialista no mestre**, que estuda o livro antes de julgar; um leitor frio; um verificador de fatos) → v2 reescrita por capítulo com as críticas e o guia da revolta → verificação final com edição direta.
- **O limite de uso pode derrubar agentes em paralelo.** Os quatro que falharam voltaram com `SendMessage` e continuaram de onde pararam. Com muitos agentes de uma vez, planejar a retomada.
- Eu li os relatórios, não o manuscrito inteiro: dizer isso ao Raffa e lembrar que a troca do PDF é fácil.

**Tamanho: orçamento de páginas**
- Em 12 pt, página 4:5 (512x640 pt), cerca de **270 palavras por página cheia**. 18,7 mil palavras deram ~70 páginas. Para um livro de ~120 páginas com 12 pranchas: tipografia de 12,9 pt com entrelinha de 20 pt, **divisórias de parte** e peças de **inquérito** (depoimentos crus de gente comum, inventados, com vozes rudes e que discordam do livro) depois dos capítulos de área. O Raffa pediu "encorpado, ~120 páginas": calcular o orçamento antes de prometer.

**Título e subtítulo**
- Capítulos de pergunta ("Por que o pobre mora onde alaga?") e de tese ("Você paga para a crise continuar") funcionaram, e o Raffa pediu mais polêmica onde nenhuma opção servia. O subtítulo saiu de uma frase dele e de variações em três batidas: **"Quem lucra. Quem paga. Quem cala."** O `plan-set` continua sem campo de subtítulo: o título do catálogo fica só "O Planeta Não É de Todos".
- Prompt de pranchas: **explicar brevemente a intenção da ilustração** junto de cada prompt em bloco de código (pedido do Raffa).

**Pranchas: o erro de repetir a piada**
- Um elemento fixo em toda prancha (a "fatura" vermelha, a metáfora da conta) **incomodou o Raffa antes de mim**: virou o assunto da imagem. A regra do livro anterior (variar câmera, escala e ambiente) vale também para o motivo: **a piada fixa só aparece onde conta algo**, e a volta depois de uma ausência (a fatura devolvida no fechamento) tem mais força.
- **Também repeti o ambiente:** três pranchas seguidas com enchente. Antes de pedir a prancha, listar ao Raffa o ambiente de cada uma para não repetir (água só onde o capítulo é de água).
- Estilo do miolo: **gravura em linóleo em duas cores** (preto e vermelho-terra), mais forte que a capa digital. A capa do Raffa (digital pintada) e o miolo em gravura conviveram bem. Dez das doze pranchas saíram **melhores que o prompt**: aceitar o que o gerador acrescenta quando serve ao capítulo.

**Kit reutilizável (tudo em `sharebook-ebook-importer/originals/o-planeta-nao-e-de-todos/`; copiar e adaptar no próximo livro)**
- **Pipeline de PDF mais completo:** `build_book.py`, `build_manuscript.py`, `book.css` e `print_pdf.mjs` deste livro suportam **divisórias de parte** (com sumário em partes), **peças extras entre capítulos** (`chapters_extra/inquerito-NN.md`, inseridas depois do capítulo de mesmo número), `PLATES` com prancha de mapa antes de uma parte, tipografia de 12,9 pt com entrelinha de 20 pt, controle de órfãs e de título solto (`break-after: avoid`). Para um Original de ensaio com ~120 páginas, copiar daqui, não do *Quem Pensa por Você?*.
- **Guias de escrita para escritores em paralelo:** `guia-de-escrita.md` (regras de ouro, formato do capítulo, autocheck), `guia-v2.md` (o que mudar na reescrita: cortar o selo de honestidade, revolta com endereço, defesa do pobre, mais cena e menos dado, relatos que discordam, profissões que não se repetem) e `guia-voz-de-revolta.md` (modelo de como estudar a indignação de um mestre).
- **Dossiê e controle de qualidade:** `pesquisa-*.md` (formato: 8 a 12 fatos verificados por capítulo, 3 comparações, 2 paradoxos, 1 exceção, 3 sementes de relato, frase curta do mestre), `critica-castro.md` e `critica-leitor.md` (exemplos de crítica: especialista no mestre e leitor frio) e `verificacao-fatos-v2.md` (tabela de afirmação, fonte, status e correção).
- **Ordem de trabalho com mestre de voz:** aquecimento de 3 rodadas (`voz-castro.md`, `aquecimento-tentativas.md`) → página de posição e `voz.md` → dossiê por capítulo → guia de escrita → escritores em paralelo → críticos → guia de revolta → v2 → verificador com edição direta → PDF → pranchas uma a uma → publicação.

### Lições de *A Anatomia do Poder* (Raffa, 2026-12-18 a 12-19)

**Livro:** ensaio de poder para o leitor ambicioso, 24 Princípios em quatro partes, voz-molde de Robert Greene, 132 páginas (capa, 12 pranchas, Fontes). Pasta: `sharebook-ebook-importer/originals/a-anatomia-do-poder/` (`README.md` resume as decisões).

- **Voz-molde de autor de manual: copiar o molde, nunca o conteúdo.** Aquecimento de seis rodadas (título de uma lei, minha versão às cegas, comparação com a dele). Lição central: **exagere a regra, não o narrador.** Minhas versões "ousadas" ficaram com voz de colunista ("isso é repugnante"); o autor-mestre é extremo na regra e frio no caso, e deixa a moral para o leitor. Rótulos próprios (A regra, O caso, O método, O objeto, A voz, Quando falha, O preço), leis próprias ("Princípio"), casos diferentes dos dele (dois casos centrais do mestre, Fouché e Lutero, foram trocados depois da crítica). Homenagem só na Nota editorial, simples, sem aviso.
- **O diferencial editorial entra como seção fixa.** "O preço" (o custo do método para quem está do outro lado, com um fato) é a marca do livro e sobrevive às críticas. Identidade dita pelo Raffa: **lucidez política sem cinismo moral; o leitor sai menos ingênuo, não mais cruel.**
- **Casos reais exigem pesquisa por parte e fact-check pesado.** Quatro pesquisadores (dossiê com [V], [V*] só enciclopédia, [?] e "risco"), três verificadores com edição direta (cerca de 430 afirmações, cerca de 70 corrigidas, 10 removidas). Erros típicos: lenda contada como fato, duas frases de depoimento coladas numa só citação, datas de capítulo antigas mal ancoradas, causalidade inferida. **Nunca inventar citação**: no aquecimento eu atribuí uma frase a Truman e criei uma epígrafe; ambas foram descartadas. Epígrafe só conferida em fonte aberta e registrada em `epigrafes-conferidas.md`, com no máximo duas por autor.
- **A receita visível foi o principal defeito do v1** (leitor frio): "Você acha que… É o contrário" nos 24, "Sinal:" 39 vezes, Reversão abrindo igual em 22. Cura que funcionou: **mapa de formas do método por Princípio** (lances numerados, parágrafo único, faça/não faça, por tempo, se/então, quatro perguntas, roteiro de fala), proibição das aberturas repetidas, no máximo uma remissão por capítulo, segundo caso entrando em pontos diferentes. Critica dupla (especialista no mestre 7,0 de fidelidade e 5,5 de ousadia; leitor frio) antes da v2.
- **Pipeline que funcionou:** aquecimento → leis/Princípios aprovados → 4 pesquisadores + guia de escrita em paralelo → decisões pós-pesquisa → 8 escritores + peças extras → 2 críticos → guia v2 → 9 reescritores → 3 verificadores → Fontes → PDF → pranchas → publicação. Nove agentes caíram no limite de 5 horas (429) no início da v2 e não salvaram nada; retomados com `SendMessage` no dia seguinte.
- **Subtítulo:** adiar até a obra existir. O Raffa pediu "mais maldade e polêmica" duas vezes e escolheu *Se você não joga, alguém joga com você.* entre as opções que acusam o mundo ou ameaçam o leitor. Opções que descrevem o conteúdo perdem para as que provocam.
- **Sinopse:** o Raffa escreveu a final (verbatim, unida em 3 parágrafos). O que a faz funcionar: abrir com três cenas que o leitor já viveu, uma frase seca de virada ("Nada disso é novo"), o diferencial como promessa ("o preço"), fecho na assinatura do livro e sem ressalva.
- **Capa e pranchas, direção do Raffa:** ele gerou a capa com conceito próprio (trono sobre maquinaria em corte, figuras trabalhando nos porões), melhor que a minha cadeira vazia. Pranchas: gravura antiga em papel envelhecido, preto e marfim, **vermelho-tijolo só onde tem função narrativa**, moldura ornamental igual em todas, **sem texto, números, legendas nem linhas indicadoras, sem selo**, uma metáfora forte por prancha, sem rosto de frente, **não refazer artes aprovadas**. Ele itera várias vezes e traz a versão que expressa a intenção, quase sempre melhor que a minha (o escultor e o faraó doente, o fio vermelho entre os punhos, a lupa sobre o sinal). Para acelerar, mandar vários prompts de uma vez, **todos num único bloco de código**, com a intenção em português fora do bloco.
- **Repetição de época (Raffa: "por que só temos cenas de tempos velhos?").** Cinco pranchas seguidas ficaram até o século XVI porque escolhi os objetos nos dossiês e a gravura puxa para o passado. Registrar a **época** na tabela de variedade, ao lado de câmera, escala, cenário e cor, e alternar épocas.
- **Aperto de tipografia:** título de parte (`##`) dentro do capítulo vira rótulo pequeno em caixa-alta vermelha (`h3.rotulo`); a Abertura precisou de corte de duas frases para não deixar página de duas linhas.

### Princípio: evitar repetição em tudo (Raffa, 2026-12-17)

**Repetição é o defeito que o leitor sente antes de saber nomear.** Apareceu em quatro livros seguidos, sempre pelo mesmo caminho: um bom padrão vira molde. O Raffa notou três vezes (pranchas parecidas no *Quem Pensa por Você?*, a fatura em quase toda prancha e a água em três pranchas seguidas no *Planeta*) antes de eu notar. A regra é única e vale para texto, imagem, citação, personagem e título: **o que aparece de novo precisa de um motivo; se o motivo é só "mantém o padrão", varia.**

**Registrar antes de produzir.** Antes de gerar o próximo item, listar o que já foi usado e conferir o que vem agora contra a lista:
- **Pranchas:** uma tabela com **câmera** (de cima, rente ao chão, de canto, perfil, close, frontal), **escala**, **ambiente** (rua, cozinha, rio, mesa), **motivo fixo** (gato, fatura) e **cor dominante**. A prancha nova não repete câmera nem ambiente da anterior, e nenhum ambiente aparece três vezes seguidas. Dizer ao Raffa, junto do prompt, a câmera escolhida e por que difere da anterior.
- **Capítulos:** cada escritor recebe uma **abertura própria** (lista, cena, definição da área, inventário de frases, calendário, livro-caixa) e uma estrutura própria. Receita igual em todo capítulo é o primeiro defeito que um leitor frio aponta.
- **Citações do mestre:** cada frase verbatim **uma vez** no livro inteiro, com a distribuição por capítulo definida antes da escrita.
- **Relatos e personagens:** **profissões não se repetem** entre capítulos; vozes diferentes (rude, técnica, engraçada, resignada, que discorda).
- **Tiques de condução e de fecho:** "Fiquemos", "Comecemos", "Voltemos", o selo de honestidade, o aforismo final e o animal ou objeto-assinatura no fim de capítulo. No máximo uma ocorrência no livro, ou nenhuma.
- **Dados e números:** um dado pertence a um capítulo; os outros o citam em uma linha, sem repetir o rol.
- **Títulos:** mesmo molde em todos vira lista; misturar pergunta, cena e tese.
- **Época, região e tom:** se todas as imagens ou casos caem no mesmo século ou lugar, o leitor sente (cinco pranchas só até o século XVI em *A Anatomia do Poder*). Registrar a época junto da câmera e alternar.

**Piada ou motivo fixo (o gato, a fatura) só se paga se for pequeno, escondido e variar de pose.** Quando vira o assunto da imagem, vira cartaz. Melhor ainda: **sumir por um trecho e voltar onde conta** (a fatura devolvida no fechamento teve mais força porque ficou quatro pranchas ausente).

**Como pegar:** peça a um leitor frio uma lista de repetições (frases, construções, estrutura dos relatos, finais) e passe o olho nas pranchas lado a lado, de preferência em folha de contatos. O que o Raffa sente ao ver a segunda prancha parecida com a primeira é dado, não opinião: parar e variar.

### Checklist de revisão final (antes de commitar)

```bash
cd originals/<livro>
# termos centrais: quantas vezes aparecem e onde são definidos
grep -c -i "<termo>" chapters/*.md
# ajuda profissional: deve cair em UM lugar (+ CVV)
grep -n -i -E "profissional|procure|avaliação clínica|um médico|olhar clínico" chapters/*.md
# meta-hedges
grep -n -i -E "sem alarmismo|com cautela|com honestidade|vale lembrar|é importante ressaltar|convém notar|cabe uma ressalva|ressalva" chapters/*.md
# teste da versão confiante: cada seção que hesita foi reescrita com certeza e comparada?
# disclaimers medrosos (esperado: vazio, fora uma ocorrência na nota editorial)
grep -n -i -E "não substitui|sem pretensão|vale ressaltar|que fique claro|é preciso deixar claro|recomendação individual" chapters/*.md
# repetição: tiques de condução e citações duplicadas (esperado: no máximo uma ocorrência de cada)
grep -n -o -i -E "fiquemos|comecemos|voltemos|registremos|convém" chapters/*.md | sort | uniq -c | sort -rn | head
# cada frase entre aspas de um mestre aparece em um único capítulo (conferir à mão a lista de citações)
# manuscrito gerado reproduz os capítulos e git está limpo
python3 build_manuscript.py && git diff --check
```

Aceite: nenhum motivo, ambiente, câmera, abertura, citação ou profissão se repete sem motivo; o termo central tem uma definição com posição; a orientação de ajuda aparece em um lugar; nenhum meta-hedge sobrou; cada
capítulo tem uma ideia memorável nomeável em uma frase; as afirmações de saúde estão no `revisao-factual`.

### Outras decisões do vol. 01 que valem como padrão

- **Narrador coletivo** ("vamos"), sem "eu" de autor e sem credencial inventada. Assinatura "Sharebook Originals, ano". Nunca inventar nome de autor, revisor ou citação. Apoio de IA: declarar na nota editorial (decisão do Raffa, 2026-12-07).
- **Vinhetas compostas** declaradas como ilustrativas; números hipotéticos assumidos como tal.
- **Exercícios:** poucos, curtos, sempre opcionais, só se úteis.
- **Remissões a outros volumes:** discretas, sem título.
- **Tamanho:** ~230 palavras/página no preset 4:5; 8.400 palavras de corpo + 900 de fontes ≈ 44–50 páginas. A extensão serve ao conteúdo.
- **Sinopse** no modo clique: gancho em até 2 linhas, promessa + 1 detalhe concreto verificável do livro, chamada emocional. Sem "(a)" de gênero: reformular.

## Estrutura sugerida de arquivos

Exemplo saudável:

```text
playbooks/importers/escrever-livros/
  escrever-livros/
    meu-livro-manuscrito-v1.md
    meu-livro-book.html
    meu-livro-book.pdf
    assets/
      meu-livro-capa.png
      cover-prompt.txt
```

## Anti-padrões

- tentar resolver tudo só com Markdown cru e rezar para o PDF sair bonito
- usar SVG manual para “arte bonita” ou diagrama sedutor
- insistir em infográfico de IA quando a lógica/texto ainda estão tortos
- aceitar capa local pior só porque o pipeline é mais automático
- deixar o PDF final com header/footer de navegador
- tratar arquivo gerado como vitória antes de abrir e olhar
- deixar o mesmo motivo, ambiente ou câmera aparecer em prancha após prancha, ou a mesma abertura em capítulo após capítulo, porque "é o padrão do livro" (ver o princípio de evitar repetição)

## Heurística de decisão

Quando houver dúvida:

1. O texto já está editorialmente pronto?
2. A capa está realmente forte ou só “ok”?
3. O visual extra ajuda mesmo ou só aumenta risco?
4. O HTML está mais bonito do que a versão anterior?
5. O PDF final parece livro ou parece exportação?

## Frase de bolso

No Sharebook, livro digital bom não nasce de automação cega. Nasce de texto bem costurado, capa forte e PDF limpo.
