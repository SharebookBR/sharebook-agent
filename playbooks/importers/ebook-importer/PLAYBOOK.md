---
name: public-ebook-importer
description: Opera e recupera o importer de ebooks públicos/gratuitos do Sharebook. Use quando precisar sincronizar fila, rodar triagem mecânica, preparar publicação, publicar/aprovar ebooks, revisar status canônico, diagnosticar ambiente, ou operar o ciclo manual Windows para itens source_blocked.
---

# Sharebook Public Ebook Importer

Um playbook. Uma porta. Sem teatro.

## Regra dura nº 1 — CLI sempre, nunca banco direto

Toda operação do importer passa pelo **CLI** (`cli.py`), nunca por acesso direto ao PostgreSQL.

- É **proibido** conectar no banco na mão (psql, inspecionar DSN, fuçar túnel, ler/editar `metadata_json` por SQL) para "descobrir estado". Isso gasta tokens, arrisca o schema e ignora as validações que o CLI já faz.
- Se o CLI falhar com `Connection refused`, o problema é o DSN apontando para o host direto. O conserto canônico é apontar para o **túnel local** (127.0.0.1:15432), não investigar o banco.

### Atalho à prova de erro (container OpenClaw)

Use o wrapper, que reescreve o DSN para o túnel e chama o CLI:

```bash
bash /data/workspace/sharebook-ebook-importer/cli.sh <comando> [args...]
# ex.:
bash /data/workspace/sharebook-ebook-importer/cli.sh status
bash /data/workspace/sharebook-ebook-importer/cli.sh publish-once --id 1872
```

O túnel (`pg_tunnel.py`) deve estar de pé; o wrapper não altera `.env` nem o banco.

O wrapper também aponta `SHAREBOOK_PROD_PG_RO_HOST/PORT` para o túnel. Sem isso, a checagem de título repetido da triagem (`triage.prod_check`) tentava o host direto, levava `Connection refused` e seguia como "não é duplicata" em silêncio (corrigido em 2026-11-14). Se aparecer `triage.prod_check_error` no log, a trava de duplicata não rodou.

Se o checkout do container não tiver credencial para `git pull`, levar commits com `git bundle create <arq> <base>..master` no Windows, copiar por SFTP + `docker cp` e rodar `git fetch <arq> master:refs/remotes/origin/master && git merge --ff-only origin/master` como `node` (com `-c safe.directory=*`). Não copiar arquivo solto para o checkout: modificação local trava o próximo pull.

## Documentos deste playbook

- **`PLAYBOOK.md`** (este arquivo) — operação canônica, workflow, guardrails, hardening
- **`windows-manual.md`** — ciclo completo no Windows para PDFs baixados manualmente
- **`scripts/`** — scripts operacionais, indexados na seção **Scripts** deste arquivo

---

## Quando usar

- sincronizar source/fila
- rodar `triage-once` ou `publish-once`
- revisar `triage_retry`, `publish_retry`, `error`, `waiting_editorial`, `waiting_publish` por ID
- diagnosticar ausência de bins/deps no ambiente
- operar handoff editorial automático (`editor-next` + `plan-set`)
- ciclo manual Windows → ver `windows-manual.md`

---

## Fonte da verdade

Antes de diagnosticar, partir do repo local do importer:

- `C:\Repos\SHAREBOOK\sharebook-ebook-importer\README.md`
- `C:\Repos\SHAREBOOK\sharebook-ebook-importer\cli.py`
- `C:\Repos\SHAREBOOK\sharebook-ebook-importer\setup-importer-cron.sh`

Se este playbook divergir do código/README do importer, o importer manda.

---

## Guardrails

- **ID Único**: `position` foi exorcizado. Toda operação manual usa `--id`.
- PostgreSQL é a única fonte da verdade. Banco: `sharebook_importer` (≠ `sharebook`).
- Não inventar status fora do conjunto canônico.
- `duplicate` não é `done`.
- `triage_rejected` conta como erro.
- `editorial_rejected` = rejeição curatorial humana pós-triagem. Não usar como atalho para falha técnica, bloqueio de source, duplicata ou rejeição automática da triagem.
- Falha temporária → `triage_retry` (triage worker) ou `publish_retry` (publish worker), não `error`.
- Editorial faltando → `waiting_editorial`, não mascarar como erro técnico.
- **`metadata_json` é acumulativo**: merge sempre, nunca sobrescrever cegamente.
- **`sys.executable`**: nunca hardcode `python3` — no Windows resolve para stub do Microsoft Store.
- **Paths para o container usam `PurePosixPath`, não `Path`**: um helper Windows que monta caminho consumido pelo container Linux (ex: registrar asset materializado) quebra silenciosamente se usar `pathlib.Path` — ele grava barra invertida (`\`), e o dry-run falha com algo como "item sem PDF materializado pela triagem" sem publicar nada. Usar `pathlib.PurePosixPath` para qualquer caminho que cruze a fronteira Windows→container.
- **Sync de schema → varrer scripts/**: ao redesenhar nomes de status ou colunas, varrer `playbooks/importers/ebook-importer/scripts/` além dos arquivos `.md`. Scripts Python dependem dos mesmos nomes e quebram silenciosamente se ficarem desatualizados.
- **Sync de schema inclui os scripts deste pacote**: scripts de preparo editorial Windows local (`inspect_item.py`, `plan_set.py`) leem/escrevem no mesmo schema `importer.queue_items`. Incidente real (2026-06-30): `inspect_item.py` quebrou consultando coluna removida `qi.attempts`, corrigida para `triage_attempts`/`publish_attempts`. Ao redesenhar schema, varrer `playbooks/importers/ebook-importer/scripts/*.py`.
- **Editorial por source vive no banco**: `importer.sources.editorial_prompt` é a fonte da verdade para instruções específicas daquela fonte. A política global de inclusão deste playbook prevalece: prompt de source não pode exigir licença positiva, rejeitar tecnologia legada ou descartar obra por mera incerteza sem nova decisão explícita do Raffa.
- **Viés de inclusão**: fortalecer o catálogo é o padrão. Dúvida não é motivo de rejeição; rejeitar por direitos autorais somente com evidência concreta de que o Sharebook não pode distribuir a obra.
- **Categorias sempre folha**: consultar `GET /api/category/Counts` antes de mapear. Nunca inventar.

---

## Status canônico

```
waiting_triage → triaging → waiting_editorial → editing → waiting_publish → publishing → done
                           ↘ triage_rejected
                           ↘ source_blocked
                           ↘ triage_retry
                           ↘ editorial_rejected
                           ↘ publish_retry (origem: publish worker)
                           ↘ duplicate
                           ↘ error
```

---

## Workflow canônico

### Missão explícita na sincronização de fila

Ao sincronizar uma source específica, passar sempre `--mission` explicitamente.
Se uma sincronização acidental injetar itens de outra missão, executar primeiro
`prune-queue` em modo de prévia e remover somente registros fora da missão que
nunca foram processados; preservar itens com livro, tentativas ou histórico.

Os comandos abaixo são do CLI do importer e independem de habitat. O OpenClaw entrou em reativação em 2026-08-30, mas gateway online não prova worker agendado — ver "Agendamento: onde olhar". Enquanto o cron Linux não passar pelo preflight, a execução canônica continua manual no Windows (`windows-manual.md`).

### 1. Triagem mecânica

```powershell
cd C:\Repos\SHAREBOOK\sharebook-ebook-importer
python cli.py triage-once --source <SOURCE>
# ou por ID específico:
python cli.py triage-once --id <ID>
```

Credenciais vêm de `C:\Repos\SHAREBOOK\sharebook-agent\.env`.

O `triage_worker.py` pega item em `waiting_triage`, extrai via `extractors/`, valida PDF, encaminha para `waiting_editorial`, `triage_rejected`, `source_blocked` ou `triage_retry`.

### 2. Handoff editorial

```bash
python cli.py editor-next --source <SOURCE>
python cli.py plan-set --id <ID> --category-id <UUID> --synopsis-file <FILE> --author "<AUTOR>"
```

Saídas legítimas do handoff:
- publicar o plano via `plan-set`
- rejeitar editorialmente via `editorial-reject`

Não usar `status-set` genérico para rejeição curatorial. O caminho canônico é `python cli.py editorial-reject --id <ID> --reason "<motivo humano>"`.

Para source Project Gutenberg que exige tradução e PDF final, o agente de preparo editorial deve ler `../sharebook-pdf-typesetting/PLAYBOOK.md` antes de gerar, revisar ou aprovar o PDF.

Para `project_gutenberg_witches_magic`, essa leitura é obrigatória sempre que o item chegar ao preparo editorial: a edição Sharebook combina capa autoral 4:5, página institucional, miolo traduzido e publicação final.

Para traduções que geram PDF final próprio, nunca atualizar `metadata_json.manifest.downloaded_pdf_path` por SQL/Python manual como caminho normal. Use a interface de alto nível do importer:

```bash
python cli.py final-artifact-set \
  --id <ID> \
  --pdf-path <PDF_FINAL> \
  --cover-path <CAPA_FINAL> \
  --kind translated_illustrated_pt_br \
  --included-plates <N> \
  --excluded-asset map \
  --excluded-asset frontispiece
```

Fluxo recomendado:

1. `translation-set` registra a tradução e devolve o item para `waiting_editorial`.
2. `final-artifact-set` registra PDF/capa finais no manifest e valida PDF/capa antes da escrita.
3. `plan-set` registra título, autor, categoria e sinopse.
4. `publish-once --id <ID> --dry-run` valida o pacote.
5. `publish-once --id <ID>` publica.

O agente não deve precisar conhecer a estrutura interna do `metadata_json` para publicar uma tradução.

#### Tradução pesada em job offline (habitat sem banco)

> **Autonomia na tradução (preferência do Raffa, 2026-10-22; vale SÓ para tradução literária offline, não é regra geral).** No trabalho de tradução e QA, o agente decide pelo critério de fidelidade ao original, registra a decisão e o que muda se o Raffa discordar em `qa.md`, e corrige de saída o que ele mesmo marcaria como "soa estranho" (caso: `it` de Heathcliff criança vertido com concordância feminina; o certo era o masculino, sem consultá-lo). Perguntar só o que é irreversível ou externo (publicar, apagar, gastar) ou muda a direção do livro (título, escopo, política editorial). Em outros contextos, por exemplo criação de features, o padrão é o contrário: discutir antes de executar, conforme `AGENTS.md`.

Quando a tradução roda num habitat sem acesso ao Postgres (ex.: Claude Code web), o orquestrador com banco (OpenClaw) faz `translation-next` e materializa um job versionado em `sharebook-ebook-importer/translation_jobs/<source>/<id>-<slug>/`, com `input/` (brief, original, payload, prompt, manifest de imagens) e `output/`. O tradutor mexe só em `output/` e faz commit direto na master, uma vez por lote. Depois, o orquestrador puxa e roda `translation-set --translated-manuscript .../output/translated.md`.

Padrão validado no item 1869 (27/09/2026, ≈234 mil palavras), com referência completa em `translation_jobs/project_gutenberg_witches_magic/1869-the-lancashire-witches/output/`:
- `tools/split_source.py` divide o original em um segmento por capítulo (`segments.json`); `output/chapters/*.md` são a fonte de verdade; `tools/build_manuscript.py` gera o `translated.md`, que nunca se edita à mão, e recusa se faltar capítulo, ilustração ou nota; `tools/check_chapters.py` confere parágrafos 1:1, a razão de palavras e o resíduo de inglês.
- O glossário é fixado antes da primeira rodada (nomes, tratamentos, títulos dos capítulos, registro dialetal) e cresce a cada lote. O orquestrador revisa e uniformiza cada lote antes do commit, e termo divergente entre lotes volta para o glossário na hora.
- Limite de subagentes: 3 é o teto de partida (memória de 25/09). No item 1869, 5 funcionaram com o glossário maduro e revisão ativa (ver memória de 27/09): é evidência de um livro, não regra nova. No item 1870 (28/09) o Raffa mandou voltar para 3 depois de dois estouros de limite de sessão: **paralelismo não muda o custo total em tokens, só o tamanho do estrago quando a parede chega** — com 5 em voo perdem-se 5 trabalhos, com 3 perdem-se 3.
- **A trava tem de saber em que etapa do pipeline ela roda.** No item 1870 o
  `check_chapters.py` acusou 17 falhas no livro já publicado, e as 17 eram artefato do
  `apply_images.py`: alt-text vazado do Gutenberg e lixo de navegação (`Go to Volume II`,
  `[View larger image (383K)]`) que a etapa de imagem remove **de propósito**, mais uma
  legenda inserida (`Mapa da Vila de Salem em 1692`) disparando a própria trava Salem
  Town/Vila. O manuscrito estava certo. Um verificador que grita depois da última etapa
  normal do pipeline é um verificador que vai ser ignorado — e aí ele não protege mais
  nada. Verificação de tradução roda **antes** da aplicação de imagem, ou então sabe
  descontar o que aquela etapa muda.
- **Handoff entre habitats é mecanismo de projeto, não plano B.** No item 1870 a sessão
  Claude Code web morreu por limite com 64 de 83 segmentos, e o OpenClaw retomou do estado
  commitado e fechou o livro sem precisar perguntar nada. O que fez isso funcionar não foi
  sorte: foi commit por lote e um `PROGRESS.md` que lista **nominalmente** o que falta, a
  ordem dos passos restantes e os avisos que não se descobrem lendo o texto. Não avalie a
  sessão contra o livro inteiro; avalie contra o estado que ela deixou legível para quem
  chegar depois.

Aprendido no item 1870 (≈295 mil palavras, 83 segmentos), referência em `translation_jobs/project_gutenberg_witches_magic/1870-salem-witchcraft-volumes-i-and-ii/output/`:

- **O briefing do tradutor vive num arquivo (`tools/translator_brief.md`), não no prompt.** O prompt do subagente só aponta para ele. Ganho maior não é economizar contexto do orquestrador: é que **uma regra fixada no meio do trabalho alcança os segmentos que ainda não foram traduzidos**. Quando `Old South` divergiu com 4 ocorrências ainda por traduzir, a correção entrou no glossário e valeu para elas sem precisar reescrever prompt nenhum.
- **O subagente grava a tradução ANTES de revisar a própria.** Dos dois estouros de limite do dia, no primeiro os 5 arquivos sobreviveram (já gravados) e no segundo nenhum sobreviveu (morreram lendo o briefing). O risco se concentra na largada; o arquivo em disco é o que sobrevive à morte do agente, o relatório não.
- **Trava semântica automatizada para o erro que o livro permite.** Em Salem, `the town` (a cidade) e `the village` (a Vila) são lugares diferentes, e confundi-los é erro factual disfarçado de estilo: escapou 17 vezes. O `check_chapters.py` passou a comparar quantas "vila" a tradução tem contra quantos "village" a fonte tem. **Trava estreita demais é pior que nenhuma** — a primeira versão só olhava a expressão inteira "vila de Salem" e passou verde em três segmentos errados.
- **O verificador precisa saber o formato do texto.** Segmento de interrogatório comprime muito mais que prosa ("Do you think to find mercy" → "Pensais achar misericórdia"), e o limiar calibrado em narrativa acusa falso positivo. Detectar pela mediana de palavras por parágrafo e usar a faixa correspondente — não afrouxar o limiar geral, que é como se cega uma checagem.
- **Número declarado numa lista se confere contando a lista.** A política de imagem do 1870 foi apresentada como "11 entram" e a lista sempre teve 10; o erro se propagou para notas, progresso e comentários de três ferramentas antes de ser pego pela saída de um script. Quando o texto afirma uma contagem, contar.
- **Relato de subagente não é prova, nos dois sentidos.** Houve relatório afirmando conserto que o arquivo não tinha, e relatório de falha cujo arquivo estava íntegro. Conferir sempre o texto, nunca o relato.

Aprendido nos itens 1871 e 1873:

- **Trava que dispara manda reler o segmento inteiro contra a fonte.** No item 1871 um subagente achou duas concordâncias inventadas onde a trava via uma; corrigir só a linha apontada teria produzido verde com erro dentro. O alerta é ponteiro para auditoria, não lista exaustiva de consertos.
- **Verificador verde não substitui leitura por amostra do orquestrador.** No item 1873 o `check_chapters.py` ficou verde com erros que leitor percebe (`sat his horse` virou `montou`, sujeito trocado, acréscimo/omissão). Em toda rodada, o orquestrador lê abertura, meio e fim de cada segmento contra a fonte, mais trechos citados no relatório, e pede releitura separada do subagente com contagem de parágrafos realmente relidos.
- **Pontuação e léxico de alto impacto entram no glossário antes da rodada 1.** No item 1873, `--` da fonte virou reticências em 13 segmentos antes de a divergência aparecer; `devil`, nomes próprios e tratamentos também divergiram entre agentes. Fixar essas regras no glossário antes de delegar custa pouco e evita correção em massa.
- **Pré-teste do job antes de traduzir.** Conferir o corte do último segmento (`THE END` vs licença do Gutenberg) e rodar o montador numa cópia com capítulos-stub antes da produção. No item 1873, a licença entrou no segmento final e o montador duplicaria cabeçalho; nenhum dos dois defeitos era visível para o verificador de tradução.
- **Ambiguidade deliberada da fonte se preserva.** Se o original deixa gênero, causa ou incoerência em aberto, a tradução não deve decidir por elegância local. Registrar a decisão em `qa.md`/`notes.md`, não resolver a obra no lugar do autor.

Aprendido nos itens 1886 e 1887 (Les Liaisons dangereuses, Le Fantôme de l'Opéra; 2026-10-23/24), referência em `translation_jobs/project_gutenberg_dangerous_loves/1886-les-liaisons-dangereuses/output/` e `.../1887-le-fantome-de-l-opera/output/`:

- **Manifesto de cabeçalhos por posição de parágrafo.** O `split_source.py` grava em `segments.json`, por segmento, o índice de cada parágrafo que é cabeçalho (`CARTA N`, `CAPÍTULO N`, título livre em caixa alta `@TITLE`). O montador e o verificador recusam cabeçalho fora do lugar e o título em caixa baixa; livro epistolar (175 cartas) e livro com número + título de capítulo cabem no mesmo desenho.
- **Tratamento `vous`/`tu` fixado por PAR de correspondentes, antes da rodada 1, e ampliado a cada rodada.** O glossário lista o par e a exceção (mãe a filha, velha a jovem, mentor a discípulo); o `qa.md` registra cada mudança de registro da fonte (ela é lance da trama) e cada assimetria que o português perde. Par novo sem precedente: o subagente decide, relata, e o orquestrador uniformiza antes do commit.
- **Subagente que admite não ter relido tudo:** `SendMessage` ao mesmo agente exigindo a passada completa com `pair.py` e a contagem exata; só se audita o segmento depois. Aconteceu em duas das cinco rodadas do 1886.
- **PDF final sempre confere com o manuscrito.** Extrair o texto do PDF (`pdftotext`), normalizar (espaços, hifenização, marcadores `[N]`, dígitos) e exigir que cada parágrafo de `translated.md` apareça em ordem. Esse teste pegou o PDF do Carmilla (1883) refeito antes de três correções de diminutivos: manuscrito corrigido não significa PDF corrigido. Corrigiu `translated.md` depois do PDF, regere o PDF.
- **Página institucional canônica na página 2.** O asset `playbooks/product-ux/art-director/assets/sharebook-translation-page-02.jpg` entra depois da capa em TODO PDF de tradução. No 1886 foi esquecida e só apareceu quando o Raffa notou; entra na lista de validação (`pdfimages -list` = capa + institucional + N pranchas).
- **Ilustrações não são capítulos.** Com 16 pranchas para 175 cartas, cada prancha vai antes (ou depois) de uma carta, nunca no meio; a numeração das imagens é ordem de produção, não de leitura. Mapa `carta -> prancha` em `PLATE_FOR_LETTER`/`PLATE_FOR_CHAPTER` do `build_pdf.py`, planejamento e dúvidas em `assets/PLAN.md`. Dúvidas de posição foram resolvidas mandando ao diretor de arte (ChatGPT) um questionário com a cena de cada prancha, a posição atual e a pergunta; ele devolveu o handoff definitivo. A cada prancha recebida, o agente descreve a cena, confere no texto e salva em `assets/` com README (personagens e consistência).
- **Capa 2:3 em página 4:5:** entra inteira (`object-fit: contain`) sobre fundo da cor da capa; não cortar nem tocar o selo Sharebook.
- **Legenda de IA** é decisão do Raffa por livro (`Ilustração criada com inteligência artificial` no rodapé de cada prancha; crédito na folha de rosto). Perguntar antes de escolher entre a forma longa e a curta.
- **PDF só quando o Raffa pedir.** Planejamento e salvamento de ilustrações não autorizam regerar o PDF; se regerou por antecipação, desfazer antes de commitar.

### 3. Publicação

```bash
python cli.py publish-once --source <SOURCE>
# ou por ID:
python cli.py publish-once --id <ID>
```

Guardrails de publish:
- `planned_cover_mode='source'` sem `manifest.downloaded_cover_path` → "capa da fonte não foi baixada"
- Publisher precisa garantir `out_dir` antes de gravar `synopsis.txt`
- Item com triagem/editorial íntegros e PDF real materializado pode falhar só no transporte do publish. Se `prepare_pdf_for_publish()` estimar payload acima de `upload_request_limit_bytes`, tentar otimização com Ghostscript; se ainda exceder, tratar como gargalo de upload/publish, não como falha de triagem.
- Não tratar PDF fake como solução padrão. Para PDF grande demais, o conserto estrutural preferido é melhorar o fluxo de upload de arquivos grandes; o workaround com fake PDF + S3 direto continua sendo exceção operacional.
- **Tamanho de PDF não é motivo suficiente para desviar do worker normal.** Medido em 2026-08-17: 34,1 MB e 35,7 MB publicaram por `publish-once --id` do Windows, uma tentativa cada, sem erro de transporte. O teto útil é ~37 MB pelo estimador do importer. Sempre tentar o worker normal primeiro e exigir a falha observada antes de escalar para fake PDF.
- **Item triado antes de 2026-08-16 precisa dos assets rematerializados** antes de qualquer publish — o volume antigo foi apagado; recriar `/data/workspace` não recria aqueles arquivos. Ver `windows-manual.md`, "Assets órfãos do volume removido".

---

## Regras editoriais

- **Preflight antes de investir em sinopse/capa**:
  1. confirmar que título da fila, conteúdo real do PDF e página oficial descrevem a mesma obra;
  2. procurar no PDF e na fonte oficial eventual proibição explícita de redistribuição; ausência de licença, copyright genérico ou silêncio não bloqueiam publicação;
  3. registrar no contexto editorial a evidência encontrada, inclusive quando o resultado for `sem proibição explícita encontrada`;
  4. buscar a obra no catálogo principal (busca semântica, não só título exato) antes de `plan-set` — duplicidade já pegou dois itens em produção (`1358` em 07-09, `Think Bayes`/`1594` em 08-13), ambos substituídos antes da mutação por essa checagem.
- Se houver proibição concreta e inequívoca de redistribuição aplicável à edição analisada, usar `triage_rejected` com a citação e a fonte da evidência. Não usar `editorial_rejected`: impedimento comprovado de distribuição é falha de publicabilidade, não rejeição curatorial.

### Licença: publicar na incerteza, rejeitar somente com proibição comprovada (regra do Raffa em 2026-08-27)

O Sharebook assume conscientemente o risco operacional de casos incertos para fortalecer o catálogo. O padrão é **publicar quando não houver proibição concreta**, apoiado pelo botão de denúncia na PDP e pela capacidade de remover rapidamente uma obra. Ausência de prova de permissão não é prova de proibição.

**Publicável** — domínio público, licença explícita de redistribuição, declaração do detentor, PDF disponibilizado publicamente sem vedação clara ou qualquer caso em que a investigação termine em incerteza honesta. Registrar a proveniência e seguir com a publicação.

**Não publicável por direitos autorais** — exige evidência afirmativa e aplicável à edição analisada, como proibição expressa de reproduzir/redistribuir, exigência explícita de autorização prévia ou confirmação confiável do titular de que o Sharebook não pode hospedar a obra.

| Sinal | Decisão operacional |
|---|---|
| PDF acessível publicamente, sem vedação localizada | Publicar; registrar a fonte |
| Autor hospeda o livro inteiro gratuitamente | Publicar; a fonte oficial fortalece a proveniência |
| "Available for downloading" impresso no livro | Publicar se não houver proibição adicional |
| Ausência de aviso de copyright ou de licença | Incerteza não bloqueia; publicar |
| Gratuito mediante cadastro de e-mail | A limitação de acesso pode exigir recuperação manual, mas não prova proibição de redistribuição |
| "No part may be reproduced/distributed" ou autorização prévia obrigatória | Rejeitar, salvo se outra licença posterior ou específica autorizar a edição |

**Precedentes reinterpretados em 2026-08-27**:

- `Planning Algorithms` (1371): autor oferece "Download the whole book" e não há vedação localizada → **publicável** sob a política de risco assumido.
- `LEDA` (1369): PDF completo hospedado pelos autores no MPI, sem licença declarada nem vedação localizada → **publicável** sob a política de risco assumido.
- `Calculus I` (1610): registro do Caltech declara exigência de permissão escrita da Springer → **rejeitado**, caso duro.
- `PAIP` (1384) e `The Public Domain` (1498): trazem "all rights reserved" da edição original, mas o texto adiante concede MIT e CC BY-NC-SA respectivamente → **publicáveis**. Ler o entorno antes de rejeitar por substring.

**Método**: procurar proibições no PDF e na fonte oficial; nunca concluir por substring isolada; distinguir copyright genérico de vedação explícita; em dúvida honesta, registrar a proveniência e publicar. O botão de denúncia e a remoção rápida são parte deliberada da gestão de risco, mas qualquer denúncia recebida deve ser tratada com prioridade.
- Idade, tecnologia legada, edição antiga ou aparente obsolescência nunca são critérios de rejeição. Uma obra antiga pode ser essencial para manutenção de legado e preservação de conhecimento.
- Categoria final: sempre folha
- Sinopse: 3 parágrafos
- Idioma padrão: português
- **Idioma, tradução e acessibilidade:** o padrão de publicação é miolo integral em português brasileiro. Quando a fonte íntegra estiver em outro idioma, preparar uma tradução integral e fiel para PT-BR antes do plano; registrar a edição e o idioma de partida. Se a única edição portuguesa utilizável for muito arcaica a ponto de prejudicar a leitura, produzir tradução própria em linguagem contemporânea e amigável, a partir da fonte da obra — nunca "atualizar" uma tradução de terceiro por edição superficial.
- **Fidelidade da modernização:** linguagem contemporânea não autoriza resumo, simplificação de argumentos, omissão, reordenação, adaptação livre ou higienização histórica. Preservar integralidade, estrutura, distinções conceituais, voz e contexto. Título e sinopse acompanham o idioma do miolo final; para uma tradução PT-BR, ambos ficam em português.
- **Exceção de idioma:** publicar miolo em idioma estrangeiro só com autorização explícita do Raffa. Nessa exceção, título e sinopse devem estar no mesmo idioma do miolo, para que a pessoa leitora o perceba antes de abrir o livro.
- Plano incompleto → volta para `waiting_editorial`
- Capa: preferir fonte (capa original do PDF/editora). Se a primeira página for só folha de rosto acadêmica sem valor de capa, seguir `playbooks/product-ux/cover-direction/PLAYBOOK.md`: com geração nativa, criar 3 capas distintas e escolher criticamente a melhor; sem essa capacidade, usar `playbooks/product-ux/cover-direction/scripts/cover_generate.py` como fallback local. Gerar via API OpenAI cobrada **apenas com confirmação explícita do Raffa**.
- Miolo PDF de tradução Project Gutenberg: seguir `../sharebook-pdf-typesetting/PLAYBOOK.md`. O baseline é 512 x 640 pt, proporção 4:5, Liberation Serif 12/17.2, margens 72/60 pt e conforto de leitura acima de reduzir páginas.
- PDF final de tradução Project Gutenberg: registrar com `final-artifact-set`, não por escrita manual em `metadata_json`.
- Validação pós-publicação: confirmar `done` no importer, livro íntegro na API e página pública com capa, categoria e ação de download disponíveis.

---

## Agendamento: onde olhar

O OpenClaw entrou em reativação em 2026-08-30. Há dois mecanismos independentes; só declarar cada um ativo depois de validação própria:

- cron Linux: triagem mecânica e publish Python;
- OpenClaw Automations: preparação editorial agentic.

Até o cron Linux ser instalado e produzir log/run real, o ciclo Windows continua sendo o fallback canônico.

### Cron Linux do importer

```bash
bash setup-importer-cron.sh install | status | remove | start-daemon
```

Fonte canônica: `sharebook-ebook-importer/setup-importer-cron.sh`. Defaults atuais: triagem a cada 15 minutos entre 00h e 08h; publish nos minutos 5 e 35, com limite 10; timezone `America/Sao_Paulo`. Logs em `var/logs/`; locks/estado em `var/state/`.

### OpenClaw Automations

Job histórico `editorial-preparer`. Não é triagem mecânica nem publish Python — é preparação editorial automática.

Na release estável `2026.7.1-2`:

```bash
openclaw cron status
openclaw cron list --agent main --all
openclaw cron runs --id <job-id> --limit 10
```

A documentação mais nova chama o subsistema de `openclaw automations`; detectar pela ajuda da versão instalada. Desde 2026.6.1, jobs e histórico ficam no SQLite compartilhado. `/data/.openclaw/cron/jobs.json` é apenas entrada de migração legada.

### Ordem de diagnóstico de incidente

1. `bash setup-importer-cron.sh status`
2. `var/logs/importer-cron.log`
3. Postgres: `importer.runs`, `importer.queue_items`
4. `openclaw cron status`, `openclaw cron list --agent main --all` e histórico do job relevante na release estável

---

## Bootstrap e recovery do container

Esta seção volta a ser acionável durante a reativação de 2026-08-30. Seguir também `BOOTSTRAP.md` e `playbooks/runtime/openclaw.md`; container online sem este checklist não é worker ativo.

### Checklist mínimo

1. bins básicos: `python3`, `flock`, `cron`/`crond`, `crontab`
2. deps: `ghostscript`, `psycopg2`, `PIL`
3. arquivos: `run_worker.sh`, `setup-importer-cron.sh`, `.env`
4. daemon de cron ativo
5. bloco instalado no `crontab`
6. prova real com `triage-once` e `publish-once`

### Incidente real (2026-05-23)

Daemon `cron` morreu com `pidfile` stale em `/run/crond.pid`. Sintomas: `importer-cron.log` parou em horário exato; `setup-importer-cron.sh status` mostra `cron_daemon=stopped`.

Fix:
```bash
cd /data/workspace/sharebook-ebook-importer
cron
bash setup-importer-cron.sh status
```

### Remediação rápida (container pelado)

```bash
apt-get update && apt-get install -y cron ghostscript python3-psycopg2 python3-pil
cd /data/workspace/sharebook-ebook-importer
bash setup-importer-cron.sh install && bash setup-importer-cron.sh status
```

---

## Handoff editorial — fluxo durável

- Uma leitura: `editor-next`
- Uma escrita: `plan-set`
- Uma rejeição curatorial legítima: `python cli.py editorial-reject --id <ID> --reason "<motivo humano>"`
- Recuperação de asset completo: `python cli.py recovery-asset-set --id <ID> --pdf-path <PDF> --cover-path <CAPA> --note "<evidência>"`
- Publicação criada mas sem retorno ao importer: após confirmar o livro na API e sua aprovação, usar `python cli.py publish-reconcile --id <ID> --book-id <UUID> --note "<evidência>"`. Não usar para duplicata pré-existente; só para uma criação comprovada que ficou presa em `publish_retry`/`publishing`.
- Leitura de instrução da source: `python cli.py source-editorial-prompt-show --source <SOURCE>`
- Atualização protegida da instrução: `python cli.py source-editorial-prompt-set --source <SOURCE> --prompt-file <ARQUIVO> --expected-sha256 <HASH_VIGENTE> --note "<motivo>"`
- Configuração protegida de tradução: `python cli.py source-translation-config-show --source <SOURCE>` seguida de `python cli.py source-translation-config-set --source <SOURCE> --prompt-file <ARQUIVO> --expected-sha256 <HASH_VIGENTE> --note "<motivo>"`.
- Regra editorial canônica: `importer.sources.editorial_prompt`
- Não reabrir consultas extras quando o payload concierge já trouxer o contexto
- `pg_db.mark_item()` deve preservar `metadata_json` por merge — erosão entre etapas é bug estrutural

O update do `editorial_prompt` usa o SHA-256 retornado pelo comando de leitura
como trava otimista: se outra sessão alterar a source entre leitura e escrita, o
CLI recusa a sobrescrita. Não editar `importer.sources` por SQL ou por script
one-shot quando esse comando estiver disponível.

### `editorial_rejected` — doutrina

É uma saída excepcional. Usar somente quando houver decisão humana explícita de não publicar um item que chegou ao handoff e não existir status canônico mais preciso. Dúvida, idade, legado, baixa prioridade, redundância temática ou gosto editorial não bastam.

O viés é preservar e publicar: todo livro pode ter valor para alguém. Se o Raffa não tiver determinado a rejeição e não houver impedimento comprovado, seguir com o preparo editorial.

Não usar quando o caso for:
- `triage_rejected`: existe impedimento comprovado, asset definitivamente incompatível com a missão ou proibição explícita de distribuição;
- `source_blocked`: existe possível valor, mas o acesso/asset falhou ou ficou bloqueado;
- `duplicate`: já existe no catálogo pela regra operacional de duplicidade;
- `error`/retry: falha técnica, transitória ou bug de processo.

Exemplos rápidos:
- **Usar `editorial_rejected`**: somente após uma decisão curatorial explícita do Raffa sobre aquele item ou uma classe inequívoca de itens.
- **Não usar para PDF errado ou incompleto**: iniciar recuperação da obra e manter o item recuperável; se a busca não resolver, usar `source_blocked` com evidências e próximos caminhos, não uma rejeição terminal.
- **Não usar**: URL do YouTube, landing page sem PDF, Leanpub sem PDF público, PDF corrompido, item já existente.

### Recuperação obrigatória de obra incompleta ou asset incorreto

Antes de desistir de um item cujo PDF esteja incompleto, seja apenas prefácio/capítulo, ou pertença a outra obra:

1. procurar a edição completa na página oficial do autor/editora, repositórios e releases, universidades e acervos legítimos;
2. testar títulos alternativos, nome do arquivo, edição e autoria;
3. quando subagentes estiverem autorizados e disponíveis, delegar buscas independentes em paralelo;
4. se encontrar o asset correto, atualizar a proveniência e devolver o item a `waiting_triage`;
5. se a tentativa razoável não encontrar o PDF completo, registrar fontes consultadas e mover para `source_blocked`, preservando caminho barato de retomada.

Quando o item já tiver caído indevidamente em `editorial_rejected`, não editar o
banco por fora nem usar `plan-set` para pular o editorial. Depois de validar o
PDF completo e a capa, usar `recovery-asset-set`; a rota preserva o metadata,
registra a transição e devolve o item a `waiting_editorial`.

Não publicar um fragmento fingindo ser a obra completa. O objetivo da recuperação é salvar a obra, não maquiar o asset.

### Ação canônica para rejeição editorial

Usar o comando nativo do importer:

```bash
python cli.py editorial-reject --id <ID> --reason "<motivo humano>"
```

Opcionalmente, informar `--rejected-by <identificador>`.

Esse comando registra `editorial_rejection` em `metadata_json`, copia o motivo para `last_error`, zera `retry_after`, grava histórico em `importer.queue_item_history` e move o item para `editorial_rejected`.

Nunca documentar `status-set --status editorial_rejected` como caminho principal. `status-set` é ferramenta genérica de manutenção, não semântica curatorial.

### `status-set` — fronteira correta

Usar `status-set` apenas para manutenção operacional genérica, quando o objetivo for corrigir ou destravar estado canônico sem semântica editorial própria.

Exemplos aceitáveis:
- devolver item para `waiting_triage` ou `waiting_publish` durante recovery consciente;
- destravar estado preso para nova passagem do worker;
- ajuste manual excepcional com nota operacional.

Exemplos não aceitáveis:
- rejeição curatorial pós-triagem (`editorial_rejected`);
- simular `plan-set`;
- mascarar falha técnica ou bloqueio de source como decisão humana.

### `source-url-set` — correção de fonte recuperável

Quando um item em `source_blocked` tiver alternativa pública validada para o mesmo livro, usar o CLI em vez de editar o banco:

```bash
bash /data/workspace/sharebook-ebook-importer/cli.sh source-url-set \
  --id <ID> \
  --url "<URL_PDF_OU_FONTE>" \
  --note "<por que esta fonte foi escolhida>"

bash /data/workspace/sharebook-ebook-importer/cli.sh triage-once --id <ID>
```

O comando troca `source_url`, zera `triage_attempts`, limpa `retry_after`, move para `waiting_triage`, preserva nota em `last_error` até a triagem seguinte e grava histórico como `admin`.

Se a fonte descartada tiver vedação explícita de republicação/hospedagem, registrar isso na nota. Não usar PDF tecnicamente válido que traga proibição aplicável ao Sharebook.

### Runtime OpenClaw/mini

Usar somente depois de confirmar checkout, dependências e ferramenta efetiva no container:

```bash
cd /data/workspace/sharebook-ebook-importer && sh -c 'python3 cli.py editor-next --source <SOURCE>'
```

Não separar `cd` e `python3` em steps distintos no contexto agentic/cron.

---

## Worker Hardening Patterns

### Source blocked como feedback de hardening

Quando um item em `source_blocked` for salvo manualmente, tentar preferencialmente transformar o aprendizado em melhoria do worker/crawler antes de seguir limpando a fila na mão.

Fluxo recomendado:
1. Entender por que caiu em `source_blocked`.
2. Classificar o caso como `true_blocked`, `triage_rejected` ou `recoverable`.
3. Se for `recoverable` e o padrão tiver chance razoável de se repetir, endurecer resolver/extractor/crawler e adicionar teste.
4. Só então corrigir o item e devolver para `waiting_triage` ou avançar pelo ciclo manual.

Exceções existem: WAF agressivo, fluxo assinado, domínio quebrado de forma única, curadoria rara, ou automação com custo maior que o ganho. Nesses casos, documentar o motivo e operar manualmente sem transformar exceção em arquitetura.

### Rejeição precoce (antes do extractor)

- **Vídeos**: `_VIDEO_HOSTS` + `_is_video_url()` → `triage_rejected`
- **Plataformas pagas**: `_PAID_PLATFORM_HOSTS` (ex: `leanpub.com`) + `_is_paid_platform_url()` → `triage_rejected`
- **Pirataria no Archive.org**: verificar `identifier` antes de qualquer request

### `raise_for_restricted_html`

- Manter sinais específicos de bloqueio de conteúdo
- Remover sinais genéricos de auth (`sign in`, `login`) — causam falsos positivos em Open Access
- `AUTHOR_RESTRICTED_SIGNALS`: "personal use only", "do not redistribute", etc.
- `WAF_SIGNALS`: `window.gokuProps`, `awsWafCookieDomainList`

### `classify_url_family` — ordem importa

`direct_pdf` deve ser checado **antes** de `github.io`. URLs como `user.github.io/book.pdf` são PDF direto, não Jupyter Book. Lição aprendida em produção (item 1438).

### Handlers por família

- **Wikibooks**: `en.wikibooks.org/wiki/X` → REST API `/api/rest_v1/page/pdf/X`. O endpoint pode retornar um PDF com magic bytes válidos que contém apenas a página-raiz/índice, sem os capítulos transcluídos (observado em 2026-08-24: itens 1426 e 1464). No preflight editorial, conferir contagem de páginas e presença real dos capítulos; PDF raso dispara recuperação obrigatória e, se não houver solução, `source_blocked` com evidências — nunca publicação como obra completa nem rejeição terminal imediata.
- **GitHub raw**: normalizar `github.com/.../raw/{branch}/` → `raw.githubusercontent.com` via `_normalize_github_raw_url()`
- **GitHub repo raiz**: buscar PDF na última release via `api.github.com/repos/{repo}/releases/latest`
- **Wayback**: modificador `if_` força entrega do binário sem toolbar HTML
- **IRIS da OPAS/OMS (DSpace 7)**: família `dspace7_iris` para `iris.paho.org` e `iris.who.int` (`/items/<uuid>`, `/handle/<h>`, bitstream da API, link legado `/bitstream/handle/...`). O IRIS da OPAS devolve **403 ao User-Agent completo de Chrome** do `BROWSER_HEADERS` e libera o `Mozilla/5.0` curto; a página `/items/` é Angular, sem link de PDF no HTML. O resolver vai pela API REST com headers mínimos, escolhe o PDF do bundle `ORIGINAL` (português primeiro, depois o maior) e devolve `pdf_bytes`. Não devolve `dc.title`, porque o título curado da fila manda. Teste em `tests/test_dspace7_iris.py`; origem: itens 1899 e 1912, 2026-11-14. Sintoma igual em outro repositório institucional (403 só com o UA de Chrome) → testar primeiro o UA curto antes de concluir WAF.
- **bepress**: handler dedicado `resolve_bepress_assets`
- **Microsoft Download Center**: parsear bloco JSON da página
- **Google Drive**: link `uc?export=download` sem `confirm=t` pode devolver página HTML (interstitial de vírus/tamanho) em vez do PDF. Usar a rota com `confirm=t` para obter o binário real
- **Ebook Foundation / OpenText / links `open/download?type=pdf|print_pdf`**: tentar resolver o asset PDF direto antes de desistir
- **realtimerendering** (Ray Tracing Gems): `CookieJar` + `urllib.request.build_opener` abre a página oficial primeiro, recebe cookies Cloudflare simples, depois baixa o PDF na mesma sessão — "enganador de WAF civilizado". Propaga title/author via manifest.
- **HTML-books sem PDF público direto**: classificar explicitamente por família, não mascarar como erro genérico de `%PDF`
  - `bookdown_html_book` → ex.: `clauswilke.com/dataviz/`, GitBook afins
  - `mdbook_html_book` → ex.: `relm4.org/book/stable/`, `gtk-rs`
  - `browser_print_html_book` → ex.: `raytracing.github.io`, `pbr-book.org`
- O erro canônico deve explicar a família (`livro HTML/bookdown...`, `livro HTML/mdBook...`) para diferenciar falta estrutural de PDF público de falha transitória. `discover_assets_from_html()` emite erro semântico quando não encontra PDF redistribuível → `triage_worker` interpreta como `triage_rejected` limpo, não `source_blocked`.

### Fallback genérico pega qualquer `.pdf` da página — precisa de família explícita antes

Incidente real (2026-09-19): três itens da fila (1435, 1442, 1443), todos da source `ebook_foundation_subjects`, chegaram ao preparo editorial com o asset errado porque nenhuma família específica reconheceu a URL, e o fallback final de `discover_assets_from_html()` (`direct_patterns`) pega **o primeiro link `.pdf` que aparecer em qualquer lugar do HTML**, sem checar se tem qualquer relação com o título:

- `coursera.org/learn/...` (curso pago, não livro) → pegou um PDF de rodapé irrelevante (declaração de compliance da empresa).
- `analyticsvidhya.com/blog/...` (post de blog) → pegou um paper acadêmico citado no corpo do artigo (arXiv), sem relação com o título do "livro".
- `intechopen.com/books/...` (coletânea de capítulos avulsos, sem PDF único) → pegou o formulário de pedido de exemplar, boilerplate em toda página de livro do site.

Correção aplicada: três novas famílias em `classify_url_family()`/`resolve_source_assets()` que rejeitam **antes** de qualquer request de rede, com mensagem que bate em `_TRIAGE_REJECTED_ERROR_MARKERS` do `triage_worker.py` (precisa conter uma substring como `"nao para ebook/pdf publicavel"` ou `"sem pdf publico direto"`, já sem acento — normalização é NFKD + lowercase):

- `coursera_course` — `coursera.org/learn/` e `coursera.org/specializations/`.
- `blog_article` — `analyticsvidhya.com/blog/`. Generalizar para outros domínios de blog/listicle só quando aparecer um segundo caso real; não inventar lista extensa no escuro.
- `intechopen_book` — `intechopen.com/books/`. IntechOpen publica como coletânea de capítulos; não existe PDF único do livro na página landing.

Regressão coberta em `tests/test_ebook_foundation_classify.py` (roda com `python3 -m pytest` ou, na ausência de pytest no ambiente, chamando as funções `test_*` diretamente via `python3 -c`). Cobre a classificação da família, a não-quebra das famílias vizinhas na cadeia de `if`, e que a mensagem de erro efetivamente classifica como `triage_rejected` limpo (não `error`/`retry`) via `_TRIAGE_REJECTED_ERROR_MARKERS`.

Se aparecer um novo caso do mesmo padrão (fallback genérico pegando PDF errado), o diagnóstico rápido é comparar `manifest.original_source_url` com `manifest.source_url`: quando a URL original é uma página de curso, blog ou landing page — não um link direto de PDF ou página de livro — o extractor tem alta chance de ter pego o primeiro PDF que encontrou na página em vez do livro.

### Backoff por fase e threshold de bloqueio

Tentativas por fase (não mais global `retry_count`):
- `triage_attempts`: contadas pelo triage worker
- `publish_attempts`: contadas pelo publish worker
- Backoff indexado pelo número de tentativas da fase: 30 min (1) → 2h (2) → 12h (3+)
- **Threshold**: 5 tentativas em qualquer fase → `source_blocked`

### Triagem e recuperação por subagentes

Ao delegar itens a subagentes para triagem ou recuperação (ex.: batch de `source_blocked`, PDF incompleto ou asset incorreto), a instrução deve incluir:

1. **PDF acessível**: URL direta, sem paywall, sem login, sem WAF intransponível.
2. **Proibição comprovada**: procurar vedação explícita de reprodução/redistribuição no PDF e na fonte oficial. Licença ausente ou ambígua não bloqueia.
3. **Integridade**: confirmar que o arquivo corresponde ao título e contém a obra, não apenas capa, prefácio, capítulo ou documento diferente.

Em caso de asset errado ou incompleto, o subagente deve tentar localizar a versão correta antes de devolver o item. Dúvida de licença não é motivo de rejeição; proibição explícita deve vir acompanhada da evidência e da URL.

Formulação recomendada para a instrução ao subagente:
> "Para cada item, localize e valide o PDF completo correspondente à obra. Procure eventual proibição explícita de redistribuição no arquivo e na fonte oficial. Na ausência de proibição comprovada, trate como publicável. Se o asset estiver errado ou incompleto, tente recuperar a versão correta e registre as fontes consultadas antes de usar `source_blocked`."

### `sync_queue` — comportamento correto

Sync atualiza apenas `title` e `updated_at` em itens existentes. Nunca resetar `status`, `last_error` ou metadados operacionais.

### Hardening a partir de `source_blocked` recorrente

Não presumir heartbeat de expansão de sources só porque o OpenClaw voltou. Enquanto nenhum job específico for listado e validado por run, a varredura continua manual na revisão de triagem. O critério abaixo não mudou.

Quando aparecer `source_blocked` recorrente por família de URL, o alvo preferencial é transformar o caso em uma destas saídas:
- resolver asset PDF público reutilizável;
- classificar a família HTML de forma explícita;
- resetar o item para `waiting_triage` e colher feedback real com `triage-once`.

Quiet check sem avanço estrutural é pouco. A passada boa deixa o worker menos burro.

---

## Triagem manual assistida (WAF / browser)

Quando `source_blocked` por WAF, JS challenge ou download assinado:

Ferramentas em `C:\Repos\SHAREBOOK\sharebook-agent\tools\browser-triage`:
- `triage_fetch.js` — inspeciona página e links candidatos
- `download_probe.js` — tenta clique/download
- `save_pdf_via_fetch.js` — browser real + fetch autenticado

Procedimento:
1. Tentar worker normal primeiro
2. Baixar PDF para área neutra (`C:\Users\raffa\Downloads\`)
3. Validar magic bytes `%PDF-`
4. Materializar em `var/tmp/triage-<ID>/source.pdf` + previews + `manifest.json` — no Windows, o caminho que o worker espera é `C:\data\workspace\sharebook-ebook-importer\var\tmp\triage-<ID>\` (ver `windows-manual.md`, Passo 3b)
5. Atualizar `metadata_json` com `triage.mode = manual_browser_assisted`
6. Mover para `waiting_editorial`

Não fingir que o worker Python conseguiu sozinho.

---

## Dashboard do Importador

### admin_notes

- Campo `TEXT` em `importer.queue_items`
- Endpoint: `PATCH /Operations/ImporterItems/{id}/AdminNotes`
- Grant: `GRANT UPDATE (admin_notes)` cirúrgico

### queue_item_history

- Tabela `importer.queue_item_history` (desde 2026-05-29)
- Instrumentada em `mark_item`, `set_plan`, `set_status`
- `changed_by`: `'worker'` | `'agent'` | `'admin'`
- Colunas: `queue_item_id`, `source_id`, `from_status`, `to_status`, `changed_by`, `changed_at`

### triage_rejected — feedback visual

- `_finish()` popula `last_error` e `triage.detail` com mensagem legível em português
- Frontend `getTriageDetail()` lê `triage.detail`, com fallback para `lastError`
- Mapa `_REASON_DETAIL` no worker centraliza as traduções

### Delta D-1

`from_status` da primeira transição do dia = estado à meia-noite. Timezone: `America/Sao_Paulo`.

---

## Diagnóstico mínimo

- Validar `IMPORTER_DB_DSN`
- Se faltar `importer.queue_items`: conexão no banco errado
- Item preso em `publishing`/`triaging`/`editing`: destravar conscientemente
- Confiar no README do importer mais do que em memória antiga

---

Este playbook não substitui julgamento curatorial. Ela descreve a operação do importer.

---

## Scripts

Scripts em `playbooks/importers/ebook-importer/scripts/`. Regra: se não está aqui, não existe — crie e documente no mesmo commit.

### Ciclo manual Windows

| Script | Comando | O que faz |
|---|---|---|
| `manual_triage_windows.py` | `python ... --ids <ids>` | Triagem: valida PDF, extrai texto, monta metadata → `waiting_editorial` |
| `materialize_assets_windows.py` | `python ... --ids <ids> [--max-cover-bytes N]` | Reanima item cujos assets sumiram com o volume removido em 2026-08-16: baixa o PDF de `manifest.source_url`, renderiza e comprime a capa, reaponta os paths para Windows por merge. Idempotente |
| `materialize_assets.py` | `python ... --ids <ids> [--dsn-host H --dsn-port P] [--tmp-dir D] [--max-cover-bytes N]` | Multiplataforma: baixa o PDF de `manifest.source_url`, valida magic `%PDF-`, renderiza e comprime a capa e reaponta `manifest`/`triage` no banco. Resolve paths por habitat via `sharebook_env.resolve_runtime_path`; `--dsn-host/--dsn-port` apontam para o túnel Postgres (ex.: 127.0.0.1:15432). Não sobrescreve `metadata_json` cegamente — faz merge |
| `render_covers.py` | `python ... --ids <ids>` | Renderiza página 1 como PNG, atualiza `triage.preview_pages`. Procura o PDF em `triage-<id>\source.pdf` e depois em `Downloads\<id>.pdf` |
| `publish_fake_pdf.py` | `python ... --id <id> [--pdf-path <pdf>] [--cover-path <capa>]` | **Exceção**, não rota de PDF grande: cria com fake.pdf, envia o PDF real ao S3, aprova e marca `done`; usa `IMPORTER_DB_DSN` e renova token expirado |
| `inspect_sources.py` | `python ...` | Inventaria sources configuradas no importer |
| `migrate_editorial_prompt.py` | `python ...` | Migra prompts editoriais de source quando explicitamente necessário |

> Plano editorial via `cli.py plan-set` — não por script.

### Crawlers / alimentação de sources

| Script | O que faz |
|---|---|
| `crawl_baixelivros_quadrinhos.py` | Raspa BaixeLivros Quadrinhos, insere `waiting_triage`. Idempotente. **Template para novas sources `baixelivros_*`** |
| `crawl_ebook_foundation_subjects.py` | Parseia `free-programming-books-subjects.md`, insere entradas com PDF direto. Idempotente. **Template para novas sources `ebook_foundation_*`** |
| `inspect_baixelivros_listing.py` | Diagnóstico de estrutura de listagem. Usar ao criar nova source |

Temporários (`tmp_*.py`) ignorados pelo git.
