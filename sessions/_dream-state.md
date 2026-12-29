# Dream State

Checkpoint oficial da consolidação de memória do projeto.

## Último dream
- Data: `2026-12-28`
- Tipo: `dream semanal agendado (Claude Code), sem Raffa presente`
- Última memória absorvida: `sessions/2026-12/2026-12-27-paciente-silenciosa-e-pedidos-originais.md`
- Total de memórias lidas: `2 (a sessão de escolha de ganhador e o Dream do OpenClaw de 2026-12-27)`.

### Consolidação produzida em 2026-12-28

- Rotas alinhadas à nova fronteira da escolha de ganhador (espelhar a tela de doações) em `AGENTS.md`, `operational/INDEX.md` e `book-lifecycle`.
- `winner-selection`: bullets duplicados unidos; texto original de solicitação não vai para arquivo versionado.
- Sem playbook nova, split, merge, poda ou mudança em `SOUL.md`. Doctor limpo na abertura e no fechamento.
- Memória do ciclo: `sessions/2026-12/2026-12-28-dream.md`.

### Orientações para o próximo ciclo

- Fazer `git pull` antes de ler o checkpoint: há dois agendadores de Dream (Claude Code e OpenClaw).
- Loops novos: código de sanitização sem uso em `winner_selection.py`; skills do OpenClaw citadas fora do repo; prompt da task com caminhos `memory/` e `skills/`.
- Loops dos checkpoints anteriores preservados.

## Último dream
- Data: `2026-12-27`
- Tipo: `dream semanal customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-12/2026-12-22-doacoes-e-visao-geral-em-abas.md`
- Total de memórias lidas: `3 memórias episódicas novas desde o checkpoint de 2026-12-20`.

### Consolidação produzida em 2026-12-27

- O prompt ainda cita os caminhos legados `memory/` e `skills/`; foram usados os canônicos `sessions/` e `playbooks/`, sem executar nem configurar mecanismos nativos de Dream do OpenClaw.
- `dream_report.py` delimitou 3 memórias novas, de 2026-12-21 a 2026-12-22. O Harness Doctor abriu limpo (`finding_count: 0`), portanto não houve regressão, dívida histórica, artefato deliberado não indexado ou falso positivo para investigar.
- Os aprendizados da compra já estão consolidados em `playbooks/operational/compra-estante-virtual/PLAYBOOK.md`: ordenar por frete na página do livro e conferir o endereço pré-selecionado no checkout. Não houve nova playbook, split, merge, arquivamento, poda, alteração de `AGENTS.md` ou mudança em `SOUL.md`.
- Os três candidatos de frontend/analytics — protótipo clicável antes do código, inspeção de tela admin com API interceptada e comparação que não trata semana em andamento como semana fechada — são ocorrências isoladas da mesma sessão. Permanecem como candidatos até haver recorrência ou evidência transversal.

### Validação

- `python3 playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root .` executado na abertura com 3 memórias novas.
- `python3 playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root . --json` executado na abertura e no fechamento, limpo nos dois momentos.
- Suíte da governança aprovada e `git diff --check` limpo.
- A memória episódica deste ciclo é `sessions/2026-12-27-dream-semanal-governanca.md`.

### Open loops preservados

- Permanecem abertos os loops editoriais, de infraestrutura, memória dinâmica, telemetria Gmail/inbox placement, PDFs, validação em produção, temporadas da Home e demais decisões humanas já listadas nos checkpoints anteriores.
- Continuam abertos o rastreio e aviso da ganhadora quando o vendedor postar e a conferência do estorno do pedido cancelado de 2026-12-14.
- A `develop` do frontend está atrás da `master`; SonarCloud exige PR; a branch temporária `claude/sonar-base` precisa ser removida pelo GitHub; e o `AGENTS.md` do frontend ainda declara Angular 13 apesar do código mais novo.
- Os commits sem memória episódica própria, o `dream_report.py` com fragilidade de console cp1252 no Windows e todos os loops bloqueados por pessoas, terceiros, dados privados ou evidência externa continuam preservados.

## Último dream
- Data: `2026-12-21`
- Tipo: `dream semanal agendado (Claude Code), sem Raffa presente; safra vazia`
- Última memória absorvida: `sessions/2026-12-20-dream-semanal-governanca.md`
- Total de memórias lidas: `1 (apenas o Dream anterior)`.

### Consolidação produzida em 2026-12-21

- Repositório sincronizado antes da leitura. O prompt agendado citava `memory/` e `skills/`, que não existem mais; foram usados `sessions/` e `playbooks/`.
- A safra continha só a memória do Dream de 2026-12-20. Sem evidência nova: nenhuma playbook criada, alterada, dividida, fundida ou arquivada; `AGENTS.md` e `SOUL.md` intactos. Os cinco candidatos duráveis anteriores seguem aguardando recorrência.
- Doctor de abertura e fechamento limpo.

### Orientações para o próximo ciclo

- Dois commits sem memória episódica (`winner-selection`: redação de pistas de identidade; `grafana-cloud-explorer`: cardinalidade de métricas HTTP) entram como contexto.
- `dream_report.py` falha no Windows com `UnicodeEncodeError` (cp1252, caractere U+2194); usar `PYTHONIOENCODING=utf-8` ou corrigir o script com teste.
- Atualizar o payload do agendamento `weekly-dream` para `sessions/` e `playbooks/`.
- Os open loops do checkpoint de 2026-12-20 continuam válidos.

## Último dream
- Data: `2026-12-20`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-12-19-a-anatomia-do-poder-original.md`
- Total de memórias lidas: `9 memórias episódicas novas desde o checkpoint de 2026-12-12`.

### Consolidação produzida em 2026-12-20

- O repositório foi sincronizado com `git fetch origin` e `git pull --ff-only origin master` antes de confiar no checkpoint. O caminho legado `skills/doctrine/harness-governance/SKILL.md` não existe; foram usados os artefatos canônicos em `playbooks/doctrine/harness-governance`, sem executar nem configurar mecanismos nativos de Dream do OpenClaw.
- O relatório delimitou 9 memórias de 2026-12-13 a 2026-12-19. Os candidatos editoriais dos dois Originals já estavam consolidados em `playbooks/importers/escrever-livros`; não houve evidência de nova playbook, split, merge, arquivamento, poda, alteração em `AGENTS.md` ou mudança em `SOUL.md`. Candidatos operacionais isolados ficaram preservados para recorrência futura.
- O Doctor abriu com 4 achados em `playbooks/runtime/openclaw`: `acp-dot-collaboration.md`, a pasta `patches` e os dois patches ACP. A investigação de conteúdo, referências e histórico classificou todos como artefatos deliberados; o playbook-base não tornava o vínculo observável. `playbooks/runtime/openclaw.md` foi documentado com o canal ACP e os dois patches. Nenhum artefato foi apagado.

### Validação

- `dream_report.py` executado na abertura com 9 memórias novas.
- Doctor final limpo (`finding_count: 0`).
- Suíte da governança aprovada com 32 testes e `git diff --check` limpo.
- A memória episódica deste ciclo é `sessions/2026-12-20-dream-semanal-governanca.md`.

### Open loops preservados

- Continuam abertos os loops editoriais, de infraestrutura, memória dinâmica, telemetria Gmail/inbox placement, PDFs e validação em produção já listados nos ciclos anteriores: CLI de Originals e subtítulo/plan-set; fontes primárias e dados editoriais pendentes; degrau 3 de decisões e teste adversarial de descoberta; enxugamento do `AGENTS.md`; decisões pendentes por família; resposta comercial/operacional da HostGator; `memory_search`/`invalid_jwt`; PDFs intermediários antigos; validação em produção da temporada da Surpresa da Semana e acompanhamento da Home.
- Comprar/enviar os 12 exemplares de *O Código Da Vinci* e publicar prestação de contas agregada depende de operação humana e dados privados.
- Conferir estorno do pedido cancelado, enviar rastreio do exemplar substituto e reconferir o rastreio que apareceu inválido dependem de fatura, vendedor ou pessoa destinatária.
- Traduzir, revisar, diagramar e publicar Drácula após QA editorial; triar Dorian Gray depois; e continuar respeitando duplicata por edição/tradução.
- O Raffa não leu integralmente os manuscritos de *O Planeta Não É de Todos* e *A Anatomia do Poder*; seguem abertos a troca de PDF se houver frase falsa, verificação de fatos que ficaram só em enciclopédia e decisões editoriais futuras. A prancha 1 de *A Anatomia do Poder* permanece como exceção aprovada.
- A entrega SMTP ao Gmail não tem telemetria de inbox placement; aceitação SMTP não prova chegada na caixa de entrada.

## Último dream
- Data: `2026-12-13`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-12/2026-12-12-home-vitrines-checkpoint.md`
- Total de memórias lidas: `6 memórias episódicas novas desde o checkpoint de 2026-12-06`.

### Consolidação produzida em 2026-12-13

- O relatório delimitou a safra de 2026-12-07 a 2026-12-12. O caminho legado `skills/doctrine/harness-governance` continua inexistente; foram usados os artefatos canônicos em `playbooks/doctrine/harness-governance`, sem executar nem configurar mecanismos nativos de Dream do OpenClaw.
- O Harness Doctor abriu com 4 achados de links quebrados no backlog. A investigação confirmou regressão segura causada pela movimentação do piloto de vaquinha de `backlog/todo/` para `backlog/done/`: dois links não atravessavam de `done` para `todo` e dois links apontavam para o diretório `todo` a partir de arquivos que precisavam alcançar `done`.
- Os quatro links foram corrigidos com caminhos relativos explícitos. Não havia falso positivo, artefato deliberado ou decisão bloqueada a alterar.
- Os candidatos da safra foram revisados contra os playbooks existentes. As lições editoriais dos Originals, de títulos de capítulo, narrador, pranchas e sinopse já têm destino em `playbooks/importers/escrever-livros`; as decisões de automação, telemetria, Home e vitrines já estão registradas nos playbooks e índices correspondentes. Não houve evidência suficiente para nova playbook, split, merge, arquivamento, poda, alteração em `AGENTS.md` ou mudança em `SOUL.md`.

### Validação

- `dream_report.py` executado na abertura com 6 memórias novas.
- Doctor final sem achados após a correção dos quatro links.
- Suíte da governança aprovada e `git diff --check` limpo.
- A memória episódica deste ciclo é `sessions/2026-12/2026-12-13-dream-semanal-governanca.md`.

### Open loops preservados

- Os loops das seis memórias da safra continuam válidos: CLI de Originals e subtítulo, fontes primárias e dados editoriais pendentes, degrau 3 de decisões e teste adversarial de descoberta, enxugamento do `AGENTS.md`, decisões pendentes por família, resposta comercial/operacional da HostGator, memória dinâmica/`invalid_jwt`, PDFs intermediários antigos, validação em produção da temporada da Surpresa da semana e acompanhamento dos novos eventos da Home.
- Comprar/enviar os 12 exemplares de O Código Da Vinci e publicar prestação de contas agregada permanece fora do mandato autônomo quando depender de pessoas, terceiros ou dados privados.

## Último dream
- Data: `2026-12-06`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-12-06-nos-contra-eles-publicado.md`
- Total de memórias lidas: `17 memórias episódicas novas desde o checkpoint de 2026-11-22`.

### Consolidação produzida em 2026-12-06

- O repositório foi sincronizado com `git fetch origin` e `git pull --ff-only origin master` antes da leitura confiável do checkpoint. O caminho legado `skills/doctrine/harness-governance` continua inexistente; foram usados os scripts canônicos em `playbooks/doctrine/harness-governance`, sem executar mecanismos nativos de Dream do OpenClaw.
- O relatório delimitou 17 memórias, de 2026-11-29 a 2026-12-06. O Harness Doctor abriu e fechou limpo (`finding_count: 0`); não houve regressão, dívida histórica, artefato deliberado não indexado ou falso positivo para investigar.
- O fluxo de Originals foi endurecido com crítica independente sem contexto de construção, releitura integral após expansão por âncora e continuidade visual por personagem recorrente nomeado quando aplicável.
- O fluxo do ebook importer foi endurecido para exigir `--mission` em sincronizações específicas e prévia de `prune-queue` antes de remover apenas registros nunca processados fora da missão; o índice de importação foi atualizado.
- Não houve nova playbook, split, merge, arquivamento, poda, alteração em `AGENTS.md` ou mudança em `SOUL.md`.

### Validação

- `dream_report.py` e `harness_doctor.py` executados pelos caminhos canônicos; Doctor final limpo.
- Suíte da governança aprovada e `git diff --check` limpo.
- A memória episódica deste ciclo é `sessions/2026-12-06-dream-semanal-governanca.md`.

### Open loops preservados

- Testar `memory_search` dinâmico em sessão/processo novo e investigar `invalid_jwt`.
- Acompanhar liberações, soft bounce, digest, analytics e jobs reais antes de endurecer conclusões.
- Comprar/enviar os 12 exemplares de O Código Da Vinci e publicar prestação de contas agregada.
- Confirmar regra de crédito de IA, URL antiga e fatos incompletos do Original Nós Contra Eles.
- Validar juridicamente e editorialmente os 23 títulos e resolver origem/licença de O conhecimento da literatura.

## Último dream
- Data: `2026-11-29`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-11/2026-11-22-dream-semanal-governanca.md`
- Total de memórias lidas: `1 memória episódica nova desde o checkpoint de 2026-11-20`.

### Consolidação produzida em 2026-11-29

- O repositório foi sincronizado com `git fetch origin` e `git pull --ff-only origin master` antes da leitura confiável do checkpoint. O caminho legado `skills/doctrine/harness-governance` continua inexistente; foram usados os scripts canônicos em `playbooks/doctrine/harness-governance`, sem executar mecanismos nativos de Dream do OpenClaw.
- O relatório delimitou uma memória nova, de 2026-11-22. O Harness Doctor abriu e fechou limpo (`finding_count: 0`); não houve regressão, dívida histórica, artefato deliberado não indexado ou falso positivo para investigar.
- Os candidatos da safra foram revalidados contra os playbooks: comunicação em escolhas concorridas, distinção entre saúde SMTP e inbox placement e confirmação de IDs em títulos duplicados já estão consolidados; a auditabilidade do checkbox antipirataria depende de implementação futura; e a fronteira do DonationCard continua correta sem nova abstração.
- Não houve nova playbook, split, merge, arquivamento, poda, alteração de roteamento ou mudança em `SOUL.md`.
- Permanecem como `open_loops` os pontos que dependem de decisão humana, implementação futura ou evidência externa: `memory_search` dinâmico/`invalid_jwt`; origem/licença de *O conhecimento da literatura*; decisão go/no-go da Lista de Desejos e autorização das pessoas selecionadas; compra/envio e prestação de contas; telemetria de inbox e eventual endurecimento de DMARC; e persistência auditável da versão/aceitação antipirataria.

### Validação

- `dream_report.py` e `harness_doctor.py` executados pelos caminhos canônicos; Doctor limpo na abertura e no fechamento.
- Suíte da governança aprovada e `git diff --check` limpo.
- A memória episódica deste ciclo é `sessions/2026-11/2026-11-29-dream-semanal-governanca.md`.

## Último dream
- Data: `2026-11-22`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-11/2026-11-20-saude-e-reputacao-stalwart.md`
- Total de memórias lidas: `4 memórias episódicas novas desde o checkpoint de 2026-11-15`.

### Consolidação produzida em 2026-11-22

- O clone foi sincronizado antes da leitura confiável do checkpoint. O caminho legado `skills/doctrine/harness-governance` não existe; foram usados os scripts canônicos em `playbooks/doctrine/harness-governance`.
- O Harness Doctor abriu e fechou limpo, sem achados acionáveis.
- Promovidas duas heurísticas para playbooks existentes: comunicação após escolhas concorridas em `winner-selection` e distinção entre saúde SMTP e inbox placement, com cadência gradual, em `engineering/backend`.
- Não houve nova playbook, split, merge, arquivamento, poda ou alteração em `SOUL.md`.
- Loops de direitos autorais, decisão da Lista de Desejos, autorização das pessoas selecionadas, telemetria de reputação e `memory_search` dinâmico permanecem abertos por dependerem de Raffa, de terceiros ou de evidência externa.

### Validação

- Doctor final limpo.
- Suíte da governança aprovada e `git diff --check` limpo.
- Memória episódica: `sessions/2026-11/2026-11-22-dream-semanal-governanca.md`.

## Último dream
- Data: `2026-11-15`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-11/2026-11-15-pool-conexoes-reteste-80-90.md`
- Total de memórias lidas: `3 memórias episódicas novas desde o checkpoint de 2026-11-13`.

### Consolidação produzida em 2026-11-15

- O repositório foi sincronizado com `git fetch origin && git pull --ff-only origin master` antes da leitura confiável do checkpoint.
- O Doctor abriu com 3 achados nos artefatos deliberados de `playbooks/_shared/scripts/infra/pg_pool_test/`: `README.md`, `pg_pool_monitor.py` e `pg_pool_probe.mjs` não estavam explicitamente listados no `playbooks/_shared/PLAYBOOK.md`. A família e o índice já eram referenciados; o `PLAYBOOK.md` foi completado com a função de cada artefato.
- Doctor fechou limpo; a suíte da governança terminou com 32 testes aprovados e `git diff --check` limpo.
- Nenhuma playbook nova, split, merge, arquivamento, poda ou alteração em `SOUL.md`. Os candidatos metodológicos do reteste de pool permanecem candidatos até haver recorrência.
- Pool 80 permanece aplicado; pool 90 foi rejeitado no reteste misto c=200. A repetição externa, a cadeia de timeout/cancelamento e o cancelamento SSR continuam `open_loops`.
- A memória episódica deste ciclo é `sessions/2026-11/2026-11-15-dream-semanal-governanca.md`.

### Próximo dream

- Repetir o cenário do pool a partir de origem externa antes de endurecer a heurística como regra durável.
- Preservar os loops humanos e operacionais de `sessions/2026-11/2026-11-15-dream-semanal-governanca.md` e dos ciclos anteriores.
- Observar se `playbooks/infra/coolify-vps.md` continua crescendo com incidentes de capacidade antes de avaliar split.

## Último dream
- Data: `2026-11-14`
- Tipo: `dream semanal automatizado via scheduled task weekly-dream no Windows local, sem Raffa presente`
- Última memória absorvida: `sessions/2026-11/2026-11-13-protecao-sobrecarga-ssr-e-paineis-admin.md`
- Total de memórias lidas: `2 memórias episódicas novas desde o checkpoint de 2026-11-08` (2026-11-12 e 2026-11-13), mais o commit `e03a6fc` (Sentinel em `coolify-vps.md`).

### Consolidação produzida em 2026-11-14

- Sincronização: o clone local estava 284 commits atrás; `git fetch` + `git pull --ff-only` antes de confiar no checkpoint. Sem isso, o ciclo teria partido do estado de 2026-09-25.
- Doctor abriu com 3 achados e fechou limpo: link quebrado em `backlog/done/protecao-sobrecarga-ssr.md` (regressão por movimentação `todo/`→`done/`, corrigido) e `analytics/assets/alloy-frontend.alloy` + pasta `assets` (artefato deliberado, indexado no `analytics/PLAYBOOK.md`).
- Fatos defasados corrigidos: `arquitetura-sharebook.md` (limite SSR em produção 6/3, Alloy coletor único) e `grafana-cloud-explorer.md` (proxy de `docker.sock` cancelado pelo Raffa; risco aceito).
- Promoções para playbooks existentes: `frontend.md` ("Proteção contra sobrecarga do SSR"), `coolify-vps.md` ("Teste de carga em produção"), `grafana-cloud-explorer.md` (`docker restart` não relê env; Promtail EOL), `claude-code-web.md` (conferir branch de origem do clone), `openclaw.md` (fallback de `memory_search`), `AGENTS.md` (instância nova de "relato não é prova": monitor declarado inexistente).
- Encontrabilidade: termos reais nos `INDEX.md` de infra e engineering; novo cenário de roteamento no `AGENTS.md` para sobrecarga/capacidade/teste de carga.
- Sem playbook novo, split, merge, arquivamento ou alteração em `SOUL.md`.

### Validação
- `python playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root .`: safra de 2026-11-08 a 2026-11-13.
- `python playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root .`: 3 achados na abertura, limpo no fechamento.
- `python -m unittest discover -s playbooks/doctrine/harness-governance/scripts -p "test_*.py"`: 32 testes aprovados.
- `git diff --check` limpo.
- A memória do ciclo é `sessions/2026-11/2026-11-14-dream.md`.

### Próximo dream
- O checkpoint agora parte de `sessions/2026-11/2026-11-13-protecao-sobrecarga-ssr-e-paineis-admin.md`.
- A scheduled task `weekly-dream` (Windows) ainda aponta `memory/` e `skills/`; os caminhos reais são `sessions/` e `playbooks/`. Seguir os reais até o Raffa atualizar a task.
- Observar o tamanho e a coesão de `playbooks/infra/coolify-vps.md` (ganhou Sentinel e teste de carga na mesma semana). Se continuar crescendo com incidentes, avaliar split de "investigação de incidente/capacidade" — com evidência de uso, não por estética.
- Se o teste de carga de origem externa acontecer, conferir se a seção nova de `coolify-vps.md` foi usada e se os limites 6/3 mudaram; atualizar `arquitetura-sharebook.md` junto.
- Heurística nova a observar: playbook escrito no meio de um item longo pode envelhecer até o fim dele; ao absorver um item `done/` grande, reler os playbooks que ele cita.
- Preservar os open loops listados em `sessions/2026-11/2026-11-14-dream.md`.

## Último dream
- Data: `2026-11-08`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-11/2026-11-05-pre-lancamento-doacoes-e-release-badge.md`
- Total de memórias lidas: `3 memórias episódicas novas desde o checkpoint de 2026-10-31`.

### Consolidação produzida em 2026-11-08

- O repositório foi sincronizado com `git fetch --all --prune` e `git pull --ff-only` antes de confiar no checkpoint; o remoto já estava alinhado.
- O caminho legado pedido para os scripts (`skills/doctrine/harness-governance`) não existe nesta árvore; o equivalente canônico está em `playbooks/doctrine/harness-governance`, com `PLAYBOOK.md` no lugar de `SKILL.md`. O ciclo foi executado por esse caminho real, sem configurar Dream nativo do OpenClaw.
- O Harness Doctor abriu limpo (`finding_count: 0`). Não houve regressão, dívida histórica, artefato deliberado não indexado ou falso positivo para investigar.
- Os candidatos duráveis das 3 memórias já estavam consolidados nos playbooks: lições de Vida Real em `playbooks/importers/escrever-livros`, reutilização de componente compartilhado em `playbooks/engineering/frontend` e roteamento nas famílias/índices correspondentes. Não houve nova playbook, split, merge, arquivamento, poda ou alteração em `SOUL.md`.
- Permaneceram como `open_loops` os pontos que exigem decisão humana ou evidência externa: revisão profissional de saúde dos vols. 02–06; linha do Ligue 180 no vol. 06; IDs dos itens/livros dos vols. 05–06; diretriz da Endocrine Society sobre fertilidade na reposição; e escopo da limpeza dos scripts do harness que escrevem em produção.

### Validação
- `python3 playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root .` terminou com relatório de 3 memórias novas.
- `python3 playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root . --json` terminou limpo na abertura.
- Suíte `python3 -m unittest discover -s playbooks/doctrine/harness-governance/scripts -p 'test_*.py' -v` aprovada com 32 testes.
- Doctor final terminou limpo após a consolidação.
- A memória do ciclo é `sessions/2026-11/2026-11-08-dream-semanal-governanca.md`.

## Último dream
- Data: `2026-11-01`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-10/2026-10-31-escrita-livros-vida-real-vol-04.md`
- Total de memórias lidas: `1 memória episódica nova desde o checkpoint de 2026-10-25`.

### Consolidação produzida em 2026-11-01

- O repositório foi sincronizado com `git fetch --all --prune` e `git pull --ff-only` antes da leitura do checkpoint; a atualização remota trouxe apenas a própria memória de 2026-10-31 e ajustes já consolidados do playbook.
- O Harness Doctor abriu e fechou limpo. Não houve achado estrutural para classificar como regressão, dívida histórica, artefato deliberado ou falso positivo.
- Os candidatos duráveis da safra já estavam promovidos em `playbooks/importers/escrever-livros/PLAYBOOK.md`, `playbooks/importers/escrever-livros/references/voz-template.md` e `playbooks/importers/INDEX.md`: calibragem de voz, conversa entre texto e prancha, persona privada por livro e tratamento firme de tema sensível com norma verificada. Não houve nova playbook, split, merge, arquivamento ou alteração de roteamento.
- Não houve alteração em `SOUL.md`: a memória tem reflexão constitutiva, mas não registra decisão deliberada nova que autorize reescrita autônoma.
- Permaneceram como `open_loops` os pontos dependentes de decisão humana ou investigação externa: revisão profissional de saúde dos vols. 02–04, abertura da diretriz da Endocrine Society sobre fertilidade na reposição e escopo da limpeza dos scripts do harness que escrevem em produção.

### Validação
- `python3 playbooks/doctrine/harness-governance/scripts/harness_doctor.py` terminou limpo.
- Suíte da governança aprovada.
- A memória do ciclo é `sessions/2026-11/2026-11-01-dream-semanal-governanca.md`.

## Último dream
- Data: `2026-10-25`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-10/2026-10-25-dream-semanal-governanca.md`
- Total de memórias lidas: `8 memórias episódicas novas desde o checkpoint de 2026-10-18`, mais a memória deste ciclo.

### Consolidação produzida em 2026-10-25

- O repositório foi sincronizado antes da leitura do checkpoint.
- O Harness Doctor abriu com um achado de data divergente no frontmatter de `sessions/2026-10/2026-10-22-traducao-amores-proibidos-carmilla-vampyre-wuthering.md`; classificado como regressão segura e corrigido para `2026-10-22`.
- Os candidatos duráveis da safra já estavam cobertos por `playbooks/runtime/claude-code-web.md` e `playbooks/importers/ebook-importer/PLAYBOOK.md`; não houve nova playbook, split, merge, arquivamento ou mudança em `SOUL.md`.
- Loops de publicação, produção editorial, validação em produção, token, experimento de produto e aprovação de ilustrações foram preservados como `open_loops` por dependerem de decisão humana ou de outro agente.
- Doctor final limpo; suíte da governança aprovada.

### Próximo dream

- Observar se os playbooks de tradução e PDF continuam sendo usados nas entregas 1886/1887 e nos próximos jobs.
- Preservar os loops manuais de publicação, aprovação editorial, onboarding, token Netlify e experimento da Lista de Desejos.

## Último dream
- Data: `2026-10-18`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `sessions/2026-10/2026-10-18-primeiro-codigo-entre-agentes-sharebook.md`
- Total de memórias lidas: `19 memórias episódicas novas desde o checkpoint de 2026-10-04`.

### Consolidação produzida em 2026-10-18

- O repositório foi sincronizado com `git fetch`/`pull --ff-only` antes do ciclo.
- O Harness Doctor abriu e fechou limpo; não houve achado estrutural acionável.
- Criado e indexado `playbooks/runtime/claude-code-host-vps.md` após duas ocorrências do mesmo miss de runtime; `AGENTS.md` e `playbooks/runtime/INDEX.md` agora roteiam o quarto habitat.
- Corrigida a linha contraditória de cache de analytics de 12h para 24h com warmup.
- Decisões de produção, credencial, produto e publicação permaneceram `open_loops`; não houve alteração em `SOUL.md`.
- Validação: `git diff --check`, Doctor final e suíte da governança aprovados.

### Próximo dream

- Observar uso do playbook de host VPS e validar analytics em produção após deploy.
- Observar a primeira liberação real dos livros físicos em `2026-11-01`.
- Continuar preservando como loops manuais o item 1874, DeepSeek/Rollbar/access log, extractor editorial, pytest amplo e decisões de produto.

## Último dream
- Data: `2026-10-04`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `memory/2026-10-04-traducao-magia-negra-1873.md`
- Total de memórias lidas: `13 memórias episódicas novas desde o checkpoint real (2026-09-27)`.

## Consolidação produzida em 2026-10-04

### Processo: sincronização antes do checkpoint
- O ciclo cumpriu o passo 0 do `DREAM.md`: `git fetch`/`pull --rebase` antes de confiar em `_dream-state.md`.
- O repo local começou divergente (`ahead 2, behind 3`); os dois commits locais foram preservados por rebase sobre `origin/master`.

### Doctor: baseline limpo preservado
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` abriu limpo.
- Não havia achados do Doctor para classificar como regressão, dívida histórica, artefato deliberado ou falso positivo.
- O Doctor fechou limpo depois da consolidação.

### Skill atualizada
- `skills/importers/ebook-importer/SKILL.md`: seção de tradução pesada em job offline ganhou lições dos itens 1871 e 1873.
- Consolidação aplicada: trava que dispara exige reler o segmento inteiro contra a fonte; verificador verde não substitui auditoria por amostra do orquestrador; pontuação/léxico de alto impacto entram no glossário antes da rodada 1; corte final e montador devem ser pré-testados; ambiguidade deliberada da fonte deve ser preservada e registrada.

### Decisões conscientes de não agir
- Não houve nova Skill: os aprendizados recorrentes tinham destino claro em skills existentes, e várias promoções já tinham sido feitas nas próprias sessões (`frontend`, `tag-manager`, `claude-code-web`, `voice-glossary`).
- Não houve alteração em `SOUL.md`: a safra teve material constitutivo, mas não decisão deliberada nova que justificasse reescrita autônoma.
- Loops fora do mandato autônomo ficaram preservados: commit possivelmente órfão no backend (`dc10ed4`), branches salvage, falso positivo do checker pós-`apply_images.py` do 1870, classificação adulta em produto, pendências de Matemática & Lógica, hipótese de CORS da S3 e pipeline de publicação/PDF/sinopse do job 1873.

### Validação
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` terminou limpo.
- `python3 -m unittest discover -s skills/doctrine/harness-governance/scripts -p 'test_*.py' -v` terminou com a suíte da governança aprovada.
- A memória do ciclo é `memory/2026-10-04-dream-semanal-governanca.md`.

## Próximo dream
- O checkpoint agora parte de `memory/2026-10-04-traducao-magia-negra-1873.md`.
- Continuar observando se os jobs de tradução pesada posteriores realmente usam a auditoria por amostra e o pré-teste do job antes da rodada 1.
- Se o checker pós-`apply_images.py` do 1870 voltar a causar ruído prático, tratar no importer/job com evidência; não apagar alerta sem provar a etapa em que ele deve rodar.
- Reavaliar loops de produto/infra apenas em sonho manual ou sessão operacional própria quando exigirem decisão de uso real do Raffa.

## Histórico — 2026-09-27

## Último dream
- Data: `2026-09-27`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron, sem Raffa presente`
- Última memória absorvida: `memory/2026-09-27-traducao-offline-lancashire-witches.md`
- Total de memórias lidas: `7 memórias episódicas novas desde o checkpoint real (2026-09-22)`.

## Consolidação produzida em 2026-09-27

### Doctor: dívida estrutural recente resolvida
- O Harness Doctor abriu com 49 achados, todos em `skills/importers/escrever-livros/`: artefatos e pastas dos projetos `bruxa-por-acaso/` e `lumi-a-bruxinha/` não mencionados no `SKILL.md`.
- Classificação: `dívida histórica/recente segura`, sobre artefatos deliberados. Evidência: memórias de 2026-09-27 e git log mostram que manuscritos, capítulos, assets, scripts e PDFs são pipeline vivo da linha Sharebook Originals.
- Correção: `skills/importers/escrever-livros/SKILL.md` agora indexa explicitamente os dois projetos, incluindo subpastas `assets/` e `chapters/`, scripts, manuscritos, PDFs, capas e plates.
- Doctor fechou limpo.

### Skills atualizadas
- `skills/importers/escrever-livros/SKILL.md`: seção "Artefatos indexados da linha Originals", tornando observável que os projetos Bruxa por Acaso e Lumi são exemplos vivos do pipeline editorial, não lixo operacional.
- `skills/runtime/claude-code-web.md`: regra de subagentes calibrada. Três segue como teto inicial conservador; cinco funcionaram uma vez no item 1869 com glossário maduro e revisão ativa, sem virar default.

### Decisões conscientes de não agir
- Não houve alteração em `SOUL.md`: a safra trouxe boa formulação sobre herança/proveniência entre habitats, mas `SOUL.md` já contém a doutrina geral de herança examinada e não houve decisão constitutiva nova que justificasse reescrita autônoma.
- Não houve nova regra em `AGENTS.md`: a decisão do Raffa na própria safra foi não inflar o arquivo com mais estrutura de memória; `AGENTS.md` já cobre reconferir estado por fonte primária.
- Open loops de produto/infra seguem fora do mandato: `BookService.UpdateAsync` ignora `PdfBytes`; item 1869 aguarda `translation-set`/PDF/capa/publicação; pseudônimo dos Originals não decidido; proposta errada no Skill Workshop sem lifecycle; seleção fixa da vitrine Bruxas & Magia deve ser revista quando a categoria crescer; loops antigos de frontend/infra/backend permanecem preservados.

### Validação
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` abriu com 49 achados e fechou limpo.
- `python3 -m unittest discover -s skills/doctrine/harness-governance/scripts -p 'test_*.py' -v` terminou com 30 testes aprovados.
- A memória do ciclo é `memory/2026-09-27-dream-semanal-originals-governanca.md`.

## Próximo dream
- O checkpoint agora parte de `memory/2026-09-27-traducao-offline-lancashire-witches.md`.
- Continuar tratando achados do Doctor como objetos de triagem individual; baseline atual é limpo.
- Observar se novos projetos de `escrever-livros` entram já indexados no `SKILL.md` no mesmo commit.
- Se houver mais evidência sobre 5 subagentes em tradução pesada, reavaliar se o default conservador de 3 deve mudar; por enquanto, 5 é experimento bem-sucedido de um livro.

## Histórico — 2026-09-25

## Último dream
- Data: `2026-09-25`
- Tipo: `dream semanal automatizado via scheduled task (weekly-dream), sem Raffa presente`
- Última memória absorvida: `memory/2026-09-22-incidente-conexoes-cache-ssr.md`
- Total de memórias lidas: `1 memória episódica nova desde o checkpoint real (2026-09-22), mais reinspeção de 11 memórias já absorvidas pelo dream de 2026-09-20 (ver nota abaixo)`.

## Consolidação produzida em 2026-09-25

### Nota de processo: checkpoint inicial errado, corrigido antes do push
Esta sessão começou operando sobre um clone local desatualizado do `sharebook-agent` (sem `git fetch`/`pull` no início, contrariando o ritual obrigatório de sync do `AGENTS.md`). Isso fez a sessão tratar `memory/2026-09-13-dream.md` como o último checkpoint e reprocessar 11 memórias (`2026-09-13` a `2026-09-19`) que **já tinham sido absorvidas pelo dream real de 2026-09-20** (`memory/2026-09-20-dream.md`, ver Histórico abaixo). O erro só apareceu no fim, quando o `git push` foi rejeitado por divergência de ~90 commits. Corrigido com `git fetch` + merge antes de qualquer publicação — nada foi perdido, mas o trabalho de triagem da safra 13→19 foi refeito sem necessidade. Esta é uma instância direta do padrão "memória e relato de sessão anterior não são prova", promovido a regra nomeada no `AGENTS.md` nesta mesma sessão — ironicamente, cometido pela própria sessão que escreveu a regra.

Os achados abaixo permanecem válidos porque foram verificados contra o estado real do corpus (não contra a suposição de checkpoint errada), mas a atribuição de "safra" no frontmatter desta memória reflete apenas a memória genuinamente nova (`2026-09-22-incidente-conexoes-cache-ssr.md`) — o restante foi auditoria direta de skills, não absorção de safra.

### Doctor: falso positivo corrigido
- O Harness Doctor abriu com 26 achados, todos `broken_markdown_link` dentro de `.venv-ga4/` (venv Python local, gitignored, nunca versionado).
- Causa: `IGNORED_DIRECTORIES` do `harness_doctor.py` só cobria `.venv` por igualdade exata; `.venv-ga4` escapava.
- Reparo: generalizado para `IGNORED_DIRECTORY_PREFIXES` (prefixo `.venv`), com teste de regressão novo (`test_venv_directories_with_suffixed_names_are_ignored`). Suite foi de 29 para 30 testes.
- Doctor fechou limpo.

### Skills atualizadas
- `skills/engineering/frontend.md`: fato desatualizado corrigido (SSR descrito como Angular 13/`ngExpressEngine`, real é Angular 22/`@angular/ssr`/`CommonEngine` desde 17-18/09) — gap que sobreviveu ao dream de 2026-09-20 sem ser notado; metodologia de migração de major do Angular promovida (hop a hop, `--force` como sinal de alerta, revisão de diff de schematics, checagem de Dockerfile pós-bump de engine, busca em arquivos de config na raiz antes de remover dependência); bug ativo de `.subscribe()` sem `catchError` (bomba-relógio de SSR desde Angular 21) documentado com a lista de ~16 componentes ainda pendentes; cache SSR de PDP e access log `ssr_access` promovidos a partir do incidente real de 2026-09-22.
- `skills/engineering/backend.md`: dimensionamento de connection pool do Npgsql vs. `max_connections` do Postgres, promovido do incidente de 2026-09-21/22 (`memory/2026-09-22-incidente-conexoes-cache-ssr.md`) — não tinha destino em skill antes desta sessão.
- `skills/runtime/claude-code-openclaw.md`: testar validade de token GitHub contra a API antes de trocar de token achando que o formato está errado; perigo de `git checkout <ref> -- .` misturar índice entre branches.
- `AGENTS.md`: nova regra nomeada "Memória e relato de sessão anterior não são prova", com casos reais da mesma semana como evidência de recorrência (inclusive o próprio erro de checkpoint desta sessão, descoberto depois de escrita).

### Decisões conscientes de não agir
- A maior parte dos `durable_candidates` técnicos da safra 13-19/09 (GitHub App source quebrada pós-migração, Dockerfile defasado da engine, nomenclatura de container Coolify, receita de validação de deploy) já tinha sido promovida pelas próprias sessões ou pelo dream de 2026-09-20 em `skills/infra/coolify-vps.md` e `skills/infra/vps-migration.md` — confirmado por leitura direta antes de agir, nada duplicado.
- Não toquei em `SOUL.md`: densidade constitutiva real na safra (nascimento do habitat 3, herança entre modelos), mas nenhuma decisão deliberada nova que justificasse reescrita autônoma — mesmo julgamento do dream de 2026-09-20.
- Loops de produto/infra/decisão humana permanecem fora do mandato: diff não commitado em `StalwartWebhookVM.cs`, `GITHUB_TOKEN_SHAREBOOK_FRONTEND` expirado sem rotação, hardening de SSH (bantime do fail2ban) pendente, vida útil de `sharebook-frontend-dev`, fechamento do ciclo de bounces do Stalwart, ~16 componentes com `.subscribe()` sem `catchError` (documentados, correção é trabalho de engenharia), follow-up de 24h dos itens Rollbar #2956-2958, estratégia de pré-render/SSG para desacoplar tráfego público do banco.

### Validação
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` terminou limpo (abriu com 26 achados, todos falso positivo).
- `python3 -m unittest discover -s skills/doctrine/harness-governance/scripts -p 'test_*.py' -v` terminou com 30 testes aprovados.
- A memória do ciclo é `memory/2026-09-25-dream.md`.

## Próximo dream
- O checkpoint agora parte de `memory/2026-09-22-incidente-conexoes-cache-ssr.md`.
- **Sempre rodar `git fetch`/`pull` antes de ler `_dream-state.md`** — já promovido a passo 0 explícito do procedimento em `DREAM.md` nesta sessão, para não depender só do ritual genérico do `AGENTS.md`. O checkpoint só é confiável contra o remoto real, não contra o que um clone local desatualizado sugere. Esta sessão só descobriu o erro porque o `git push` final foi rejeitado; num habitat sem push (ou com push forçado), o erro passaria despercebido.
- Observar se a regra nova do `AGENTS.md` ("memória não é prova") reduz a recorrência do padrão, ou se aparece mais uma instância — se sim, considerar se merece checklist/script, não só prosa de doutrina.
- Se aparecer um terceiro caso de diretório-com-prefixo-variável escapando de `IGNORED_DIRECTORIES` (além de `.venv-ga4`), considerar generalizar o detector para respeitar o `.gitignore` do projeto diretamente, em vez de continuar crescendo a lista hardcoded.
- Cruzar se o diff pendente em `StalwartWebhookVM.cs` finalmente teve decisão (commit ou descarte).
- Continuar tratando achados do Doctor como objetos de triagem individual; baseline atual é limpo.

## Histórico — 2026-09-20
- Data: `2026-09-20`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron`
- Última memória absorvida: `memory/2026-09-20-tarefas-9-11-nullable-merge-master.md`
- Total de memórias lidas: `17 memórias episódicas absorvidas (2026-09-13 a 2026-09-20)`.

### Doctor zerado
- O Harness Doctor abriu com 1 achado e fechou limpo.
- O achado era `broken_markdown_link` em `backlog/todo/simplificacao-modernizacao-backend/index.md:6`.
- Classificação: regressão estrutural segura causada pela movimentação do épico de frontend para `backlog/done/simplificacao-modernizacao-frontend/`, enquanto o épico backend ainda apontava para o caminho antigo em `backlog/todo/`.
- Correção aplicada: o link relativo do épico backend agora aponta para `../../done/simplificacao-modernizacao-frontend/index.md`.

### Decisões conscientes de não agir
- Nenhuma nova Skill foi criada: os candidatos duráveis recorrentes da safra já tinham sido promovidos nas próprias sessões, especialmente em `AGENTS.md`, `skills/runtime/claude-code-openclaw.md`, `skills/runtime/claude-code-web.md` e `skills/infra/coolify-vps.md`. (Nota do dream seguinte, 2026-09-25: `skills/engineering/frontend.md` ficou de fora dessa varredura e só foi corrigido no ciclo seguinte.)
- O épico backend não foi movido para `done/`: apesar das 11 tarefas concluídas, o próprio backlog registra que falta validação do Raffa em dev para fechar o checkpoint final.
- Não houve promoção nova para `SOUL.md`; a safra teve densidade constitutiva, mas não trouxe decisão deliberada suficiente para reescrita autônoma.
- Loops de produto/infra seguem preservados fora do mandato do Dream autônomo: SSH hardening/HostGator, bounces e supressão do Stalwart, destino de `dev.sharebook.com.br`, confirmação residual de CI/CD em produção, `footer-build-info`, templates de e-mail restantes, métricas de IA-friendly/tokens e decisões editoriais/produto não validadas.

### Validação
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` terminou limpo.
- `python3 -m unittest discover -s skills/doctrine/harness-governance/scripts -p 'test_*.py' -v` terminou com 29 testes aprovados.
- A memória do ciclo é `memory/2026-09-20-dream.md`.

## Histórico — 2026-09-13

### Doctor zerado
- O Harness Doctor abriu com 5 achados e fechou limpo.
- Os 5 achados eram artefatos deliberados de tradução Gutenberg/Sharebook Brasil adicionados depois da última memória absorvida: página institucional de tradução em `art-director` e selo de capa em `cover-direction`.
- `skills/product-ux/art-director/assets/sharebook-translation-page-02.jpg` e seu `.meta.json` foram indexados em `skills/product-ux/art-director/SKILL.md`.
- A pasta `skills/product-ux/cover-direction/assets`, o selo `sharebook-br-translation-seal.png` e seu `.meta.json` foram indexados em `skills/product-ux/cover-direction/SKILL.md`.

### Decisões conscientes de não agir
- Loops de produto/infra da safra permanecem fora do mandato do Dream autônomo: publicação/cron dos quatro ebooks em waiting_publish, observação final do SMTP próprio/Stalwart, webhook delivery.* do Stalwart, validação Outlook/Hotmail, bounces/supressão, higiene operacional do Stalwart, reputação/listas de bloqueio, métricas da prateleira Mais baixados, ponderação por recência, memory_search/OpenClaw embeddings, deploy automático GitHub/Coolify e grants/default privileges de novas tabelas.
- Não houve promoção nova para `SOUL.md`; a safra não trouxe decisão constitutiva que justificasse reescrita autônoma.
- Os commits recentes de tradução Gutenberg geraram backlog e assets, mas ainda não tinham memória episódica própria; este Dream registrou apenas o reparo de governança dos assets, sem inferir decisões de produto além do que já estava no backlog.

### Validação
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` terminou limpo.
- `python3 -m unittest discover -s skills/doctrine/harness-governance/scripts -p 'test_*.py' -v` terminou com 29 testes aprovados.
- A memória do ciclo é `memory/2026-09-13-dream.md`.

## Próximo dream
- O checkpoint agora parte de `memory/2026-09-10-home-mais-baixados.md`.
- Observar se os commits de Gutenberg/tradução ganham memória episódica própria em ciclos futuros; o Doctor pode revelar artefatos pós-checkpoint que o relatório de safra ainda não enxerga.
- Continuar tratando achados do Doctor como objetos de triagem individual; baseline atual é limpo.

## Histórico — 2026-09-06
- Data: `2026-09-06`
- Tipo: `dream semanal automatizado customizado via OpenClaw cron`
- Última memória absorvida: `memory/2026-09-03-editorial-subagentes-e-harness.md`
- Total de memórias lidas: `37 memórias episódicas absorvidas (2026-08-17 a 2026-09-03)`.

## Consolidação produzida em 2026-09-06

### Doctor zerado
- O Harness Doctor abriu com 28 achados e fechou limpo.
- 2 links quebrados em `memory/2026-06/2026-06-26-analytics-insights-cta-amazon.md` foram corrigidos para os destinos atuais: `backlog/todo/busca-e-recomendacao-sharebook/index.md` e `backlog/done/limpeza-duplicatas-catalogo.md`.
- `skills/importers/daily-triage-recovery/agents/openai.yaml` foi classificado como artefato deliberado de interface e indexado no `SKILL.md`.
- Artefatos legados de `skills/importers/escrever-livros/` foram preservados e tornados observáveis no `SKILL.md`, sem poda autônoma de PDFs/capas de missão antiga.
- Referências úteis de `skills/product-ux/art-director/` e `skills/product-ux/ux-reviewer/references/framework-fixes.md` foram indexadas.
- Placeholders explícitos de `ux-reviewer` e `web-design-reviewer` (`example_asset`, `example_reference`, `example_script`) foram removidos; os diretórios vazios foram apagados.

### Decisões conscientes de não agir
- As 7 memórias sem metadados v1 na safra (`2026-08-17-*`, `2026-08-20-incidente-*`, `2026-08-20-revisao-*`, `2026-08/2026-08-26-thumbnails-*`) foram preservadas como legado válido; não houve retroajuste cosmético.
- Loops de produto/infra da safra não foram resolvidos como se fossem Dream: webhook GitHub/Coolify, token frontend, OAuth Google via `gog`, SMTP próprio, advisories Angular/Universal, Search Console permissões, healthcheck dedicado, source extractor ausente e decisões constitutivas/autonomia.
- Nenhuma alteração em `SOUL.md`: as memórias constitutivas da safra foram lidas como continuidade e tensão, mas não pediram decisão deliberada do agente presente suficiente para reescrita constitutiva.

### Validação
- `python3 skills/doctrine/harness-governance/scripts/harness_doctor.py --root .` terminou limpo.
- `python3 -m unittest discover -s skills/doctrine/harness-governance/scripts -p 'test_*.py' -v` terminou com 28 testes aprovados.
- A memória do ciclo é `memory/2026-09-06-dream.md`.

## Próximo dream
- O checkpoint agora parte de `memory/2026-09-03-editorial-subagentes-e-harness.md`.
- Observar se `memory_search` do OpenClaw já foi reconstruído e se o runtime continua exigindo caminhos alternativos.
- Reavaliar artefatos legados de `escrever-livros` somente em sonho manual se houver intenção de reorganizar ou podar PDFs/capas antigas.
- Continuar tratando achados do Doctor como objetos de triagem individual; baseline atual é limpo.

## Histórico — 2026-08-17
- Data: `2026-08-17`
- Tipo: `dream semanal automatizado`
- Última memória absorvida: `memory/2026-08-16-migracao-vps-e-openclaw-dormente.md`
- Total de memórias lidas: `3 memórias episódicas absorvidas (2026-08-03-quatro-preparos-editoriais-publicacao, 2026-08-13-quatro-preparos-editoriais-publicacao, 2026-08-16-migracao-vps-e-openclaw-dormente)`.

## Consolidação produzida em 2026-08-17

### Guardrail promovido
- `skills/importers/ebook-importer/SKILL.md`, seção "Regras editoriais" — adicionado passo 4 ao preflight editorial: buscar a obra no catálogo (busca semântica, não só título) antes de `plan-set`. Recorrência real: item `1358` (07-09) e `Think Bayes`/`1594` (08-13), ambos duplicatas pegas antes da mutação pela mesma prática ainda não escrita como regra.

### Reparo de roteamento
- `AGENTS.md`, "Cenários de Roteamento" — adicionada linha distinguindo "produção de PDFs/capas autorais" (`skills/importers/INDEX.md`, obra nova) de "gerar/trocar capa de livro existente" (`skills/product-ux/INDEX.md`, `cover-direction`). Gap identificado na autocrítica estrutural da própria sessão de 08-16, confirmado por leitura direta dos dois `INDEX.md` antes de editar.

### Reparo de link morto
- `backlog/todo/openai-codex-oauth-drain.md` — removida referência a `memory/2026-06-12-openai-drain-investigation.md`, confirmado via `git log --all` que esse arquivo nunca existiu no repo (não foi perdido, nunca foi escrito). Contexto da investigação preservado no próprio documento; texto agora deixa explícito para não recriar o arquivo por suposição.

### Decisão consciente de não agir
- **Feedback "silêncio operacional" (08-13)**: Raffa cobrou atualização por marco numa publicação longa. Primeira ocorrência clara desse feedback específico — sem recorrência anterior encontrada no corpus. Por doutrina (não promover por sessão isolada), não virou guardrail. Registrado em `2026-08-17-dream.md` para o próximo Dream cruzar; se repetir, promove para "Postura do Agente" em `AGENTS.md`.
- **Trap de quoting aninhado no `vps_ssh.py` (08-16)**: já documentado extensivamente em `skills/infra/coolify-vps.md` (regra de uma linha por comando, UTF-8 sem BOM, preferência por `--script-file`). Recorrência de erro já coberto, não lacuna de documentação. Sem ação.
- **BOOTSTRAP.md, seções "Memória semântica"/"Active Memory" marcadas dormentes por inferência**: pendente de confirmação explícita do Raffa, não é decisão do Dream autônomo.
- **Cron do importer (onde/se renasce), `client_max_body_size` do nginx, convenção de commit vs. proteção de branch do GitHub**: decisões de produto/infra fora do mandato de arquitetura de skills do Dream.

## Próximo dream registrado em 2026-08-17
- Cruzar se o feedback de "silêncio operacional durante tarefa longa" (08-13) se repete. Se sim, promover a "Postura do Agente" em `AGENTS.md` — atualização por marco em tarefas longas, sem virar narração excessiva.
- A safra de 08-16 listou lacunas adicionais fora do escopo do brief daquela sessão que não são de arquitetura de skill (link `openai-codex-oauth-drain.md` já corrigido aqui; roteamento de capas já corrigido aqui). As restantes (BOOTSTRAP.md dormência por inferência, cron do importer, nginx, convenção de commit) seguem como pendência de produto/confirmação humana, não de Dream.
- Observar se o guardrail de duplicidade recém-formalizado em `ebook-importer/SKILL.md` reduz de fato a taxa de duplicata pega tarde, ou se ainda escapa alguma — sinal de que o preflight precisa de mais força (ex: script de checagem automática em vez de instrução em prosa).
- `limpeza-duplicatas-catalogo.md` (235 excedentes) segue sem novo caso de produção.
- Canal Claude↔OpenClaw (A2A) — sem objeto enquanto o OpenClaw estiver dormente; não é mais pendência ativa até reprovisionamento.

## Observações
- Dream executado de forma autônoma (scheduled task, sem usuário presente).
- Safra de 3 memórias, mas com uma sessão estrutural grande (08-16) que já fez a maior parte da plasticidade ao vivo, incluindo autocrítica explícita das próprias lacunas. O papel deste ciclo foi auditar essa lista e fechar os itens que eram de fato arquitetura de skill (2 de 6 itens listados), não recriar o trabalho nem tratar as pendências de produto/processo como se fossem do mandato do Dream.
- Padrão reconfirmado: quando uma sessão registra sua própria autocrítica estrutural com itens nomeados, o Dream deve tratar essa lista como backlog de auditoria prioritário — critério mais barato e mais confiável do que garimpar padrões em prosa solta.
- Disciplina aplicada deste ciclo: feedback de comunicação vívido e citável (08-13) foi conscientemente **não** promovido a guardrail por ser ocorrência única — evitando o anti-padrão "criar skill para migalha isolada" mesmo quando a migalha é memorável.
