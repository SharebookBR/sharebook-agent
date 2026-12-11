# Decisões — Infra e operação

Escolhas de hospedagem, provedor, custo e operação da VPS, com o motivo. Consultar antes de propor trocar de provedor, mexer em backup ou reabrir uma decisão de infra.

**Formato de cada entrada:** data e título; **Status** (`vigente` ou `superada por <entrada>`); **Decisão**; **Por quê**; **Descartado** (alternativas e por que caíram); **Fonte** (onde está o detalhe). O porquê aqui é para ser respeitado até haver evidência contra, não reconferido a cada sessão. O estado atual das coisas (IPs, valores, versões) continua sendo conferido na fonte primária. Decisão nova entra no topo.

---

## 2026-12-10 — Estol do host: sem retry do EF; observar e abrir chamado se repetir
- **Status:** vigente.
- **Decisão:** tratar o estol de 2026-12-09 (timeout de leitura do Npgsql, ~52 s sem resposta do host) como soluço. Sem retry do EF (`EnableRetryOnFailure`) e sem investir em instrumentação pesada. Se repetir, abrir chamado na HostGator.
- **Por quê:** uma única ocorrência em 14 dias de Loki, job recuperado em 4 minutos, sem perda de trabalho (o trabalho do `OnboardingEmailSender` já estava persistido; só falhou o histórico). A causa última não foi provada (hipótese: latência de disco/hypervisor da VPS). O Raffa não quis gastar energia em evento único e não recorrente.
- **Não feito (de propósito):** retry do EF (o Raffa: "não faço questão"; o que ele quer é descobrir por que o host parou). Adiados, não descartados, no item de backlog `telemetria-host-e-postgres-pos-estol.md`: `pg_stat_statements` (exige restart do Postgres de produção) e métricas de PSI/iowait no Grafana; retomar no segundo estol.
- **Feito de barato:** `log_min_duration_statement = 1s` e `log_lock_waits = on`, sem restart, em 2026-12-10.
- **Fonte:** `playbooks/infra/coolify-vps.md` (seções "Estol do host..." e "Estado aplicado em produção — 2026-12-10"); `backlog/todo/telemetria-host-e-postgres-pos-estol.md`.

## 2026-08-17 — Hospedagem: Hostinger → HostGator (VPS)
- **Status:** vigente.
- **Decisão:** migrar o Sharebook da VPS Hostinger para a HostGator (VPS NVMe 8, 4 vCPU, 8 GB, 200 GB NVMe, modalidade "SO Simples" sem cPanel, Coolify por cima). A memória de 17/08 registra o ciclo contratado como bienal.
- **Por quê:** custo. A Hostinger cobrava R$ 1.559,88/ano na renovação (129,99 × 12, sem impostos). A HostGator saía a R$ 84,99/mês no ciclo anual (R$ 1.019,88/ano), ou R$ 69,99/mês no trienal. Economia de R$ 540 a R$ 720 por ano.
- **Não registrado:** o resultado da conversa com o comercial das duas empresas (retenção da Hostinger, preço de renovação por escrito da HostGator), que estava marcada para 17/08.
- **Descartado:** ciclo trienal da HostGator (a análise recomendava, porque trava o preço contra o salto de renovação, mas o Raffa preferiu manter a opção aberta, sem saber os requisitos de daqui a um ano); "Migração Grátis" da HostGator (vale só para cPanel/WHM, não atende uma caixa Coolify com 12 containers); cupom sobre o preço (não empilha sobre o preço já promocional).
- **Custo aceito:** a HostGator avisa que o VPS não tem backup automático, regressão real frente à Hostinger. Mitigado com backups do Coolify para o bucket do GCS.
- **Risco conhecido:** a HostGator diz que os preços do site são promocionais e não valem para renovação; há relatos de salto de 41%. Qualquer promoção da Hostinger de contratação nova tem a mesma pegadinha: comparar o preço de renovação, não o de entrada.
- **Fonte:** `sessions/2026-08/2026-08-16-migracao-vps-e-openclaw-dormente.md` (seções 3 e 4) e `sessions/2026-08/2026-08-17-migracao-hostgator-e-backups-fantasma.md` (seção 5); execução em `playbooks/infra/vps-migration.md`.
