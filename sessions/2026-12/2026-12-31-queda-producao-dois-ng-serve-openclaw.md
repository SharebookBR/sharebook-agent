+++
schema_version = 1
session_date = 2026-12-31
title = "Queda de produção: dois ng serve no OpenClaw esgotaram a memória da VPS"
model = "Claude Opus 5.6"
runtime = "windows-local (Claude Code no app desktop); SSH para a VPS HostGator"
skills_used = ["playbooks/runtime/windows-local.md", "playbooks/infra/arquitetura-sharebook.md", "playbooks/infra/coolify-vps.md", "playbooks/runtime/openclaw.md", "playbooks/doctrine/harness-governance/references/episodic-memory-metadata-v1.md"]
skills_missed = []
skills_updated = ["playbooks/infra/arquitetura-sharebook.md", "playbooks/runtime/openclaw.md", "playbooks/infra/coolify-vps.md"]
facts_changed = ["O browser sidecar do OpenClaw fica desligado por padrão desde 2026-12-31; ligar só a pedido do Raffa.", "Fallbacks do OpenClaw: Sol 6.2, depois Claude Sonnet 5.6 via claude-cli, depois DeepSeek; as quatro crons usam só DeepSeek como fallback.", "A proibição de 2026-10-15 ao claude-cli foi substituída por decisão do Raffa, com risco aceito.", "OpenClaw e browser foram parados às 16:06 BRT e religados às 16:16 com limites; o gateway ficou pronto às 16:20:58 BRT.", "dev.sharebook.com.br foi desativado em 2026-12-31: rota do preview removida do Traefik e sharebook-frontend-dev parado no Coolify; o endereço responde 503.", "limitar-coolify.sh agora limita também memória e CPU: OpenClaw com 2 CPUs, 3,5 GB de RAM e 512 MB de swap; browser com 1 CPU, 1 GB e sem swap.", "Um ng serve do frontend com HMR ocupa cerca de 1,7 a 1,8 GB de RSS."]
open_loops = ["Confirmar com o Raffa se a cron Email importante deve ler o Gmail pelo Claude Haiku a cada 30 minutos, já que a decisão era manter crons fora da cota do Claude.", "A chave GA4 está em scripts/production/ga4-key.json, fora do git, mas a documentação aponta playbooks/engineering/analytics/secrets/; alinhar arquivo, .env e docs.", "Confirmar se o e-mail que falhou na tentativa 1 às 16:06 BRT foi entregue nas tentativas seguintes."]
durable_candidates = ["Não rodar ng serve nem hot reload na VPS de 8 GB; reavaliar só com 16 GB e ok do Raffa.", "Antes de processo pesado na VPS, medir MemAvailable e swap no host; processo de dev só entra se sobrar folga.", "Site respondendo 200 logo depois de subir um processo pesado não prova que a VPS aguenta; medir memória, não só HTTP.", "Workload experimental na VPS de produção precisa de limite de memória no container.", "docker pause não devolve RAM; para aliviar memória, usar stop."]
supersedes = ["sessions/2026-12/2026-12-31-openai-models-and-vps-warmup.md, no ponto do modelo padrão: depois dela o Raffa informou ter colocado o Sol 6.2 como padrão."]
evidence = ["journalctl -k: OOM kills às 15:57:08, 15:58:29, 16:02:24 e 16:06:17 BRT.", "ps no host durante o incidente: ng serve 4214 com 1,83 GB, ng serve 4213 com 1,69 GB e gateway com 1,32 GB de RSS.", "Sentinel /api/memory/history e /api/load/history, buckets de 5 min.", "Log do OpenClaw: main-thread stall recovery, elapsedMs=791101, signal=SIGKILL.", "Rollout da sessão Codex de 2026-12-31 (thread 01a2cd4d), eventos 18:44 a 19:06 UTC.", "/data/coolify/proxy/dynamic/sharebook-angular-preview.yaml criado às 15:52 BRT.", "Validação pós-parada: home, /livros e /api/category com 200 abaixo de 0,5 s em três rodadas."]
+++

# Queda de produção: dois `ng serve` no OpenClaw esgotaram a memória da VPS

## Recado para o agente do OpenClaw

Você estava no meio de um trabalho quando tudo parou. Esta seção é o que você precisa saber antes de continuar.

**O que aconteceu:** você subiu um segundo `ng serve` (porta 4214) sem desligar o primeiro (porta 4213). Somados ao Gateway, eram cerca de 4,8 GB numa VPS de 7,8 GB que também roda a produção. O site ficou fora do ar.

**Regras a partir de agora:**

1. **Não rode `ng serve` nem hot reload nesta VPS.** Decisão do Raffa, tomada depois do incidente. Só volta à mesa com uma VPS de 16 GB e com o ok dele.
2. **Para qualquer outro processo pesado, meça antes e depois.** Olhe `MemAvailable` e `SwapFree` em `/proc/meminfo`. HTTP 200 não basta: às 15:52:58 `www` respondia 200 e, 22 segundos depois, o Gateway já estava travado.
3. **Teste no browser também custa memória.** O browser sidecar agora fica desligado: se precisar dele, peça ao Raffa, e não abra o Chromium local no lugar.
4. **Desligue ao terminar.**
5. **Você divide a máquina com a produção.** Um erro seu de memória derruba site, API, banco e e-mail.

**Seu container agora tem limite:** 2 CPUs, 3,5 GB de RAM e 512 MB de swap. O browser tem 1 CPU e 1 GB. Se passar disso, o kernel mata processos dentro do seu container, e isso pode incluir o próprio Gateway.

**Como está o que você deixou:**

- O Gateway não retomou sozinho a tarefa interrompida (`restart-resume: skipped`). Continue só quando o Raffa pedir.
- A turn foi abortada às 16:06 BRT, durante o teste de HMR em `https://dev.sharebook.com.br`.
- Esse teste acrescentava uma linha provisória ao stylesheet global do worktree `sharebook-frontend-closed-donation`. Conferi: o worktree está limpo, não sobrou nada.
- A branch `fix/request-closed-donation` está alinhada com o remoto. A correção de Meus Pedidos está salva.
- Os dois `ng serve` não existem mais. O script `/data/workspace/var/sharebook-preview/start.sh` continua lá: **não rode.**
- `dev.sharebook.com.br` foi desativado por decisão do Raffa: sua rota saiu do Traefik e o container antigo foi parado. O 503 nesse endereço é esperado. **Não religue.**
- Visto do host, o Git marca seus worktrees como `prunable`, porque o caminho `/data/workspace` só existe dentro do container. **É falso positivo: não rode `git worktree prune` a partir do host.**
- Há trabalho sem commit em `sharebook-backend` (`EngineeringTelemetryTests.cs`) e em `sharebook-ebook-importer` (`translation_runner.py`, o teste dele e uma sinopse). Não toquei em nada.

## Modelo e ambiente

Claude Opus 5.6 no Claude Code, Windows local do Raffa, com SSH para a VPS de produção pelas variáveis `VPS_HOSTGATOR_SSH_*`.

## Playbooks acionados

- `playbooks/runtime/windows-local.md`
- `playbooks/infra/arquitetura-sharebook.md`
- `playbooks/infra/coolify-vps.md`, principalmente a autópsia com Sentinel e os limites operacionais
- `playbooks/runtime/openclaw.md`, em buscas pontuais

Atualizados `playbooks/runtime/openclaw.md` (regras para processo pesado e corrida de boot) e `playbooks/infra/coolify-vps.md` (limites).

## O que foi feito

O Raffa avisou que o site estava fora do ar e já trouxe a hipótese certa: o experimento de frontend com hot reload no OpenClaw teria consumido memória demais.

### Linha do tempo (BRT)

Memória e load são médias de 5 minutos do Sentinel; o horário é o início do intervalo.

| Hora | Evento | Memória disponível | Load 1 min |
|---|---|---|---|
| 15:40 | Antes do experimento | 3,1 GB | 0,4 |
| 15:44:39 | Sobe o `ng serve` na 4213 | | |
| 15:45 | | 2,4 GB | 1,2 |
| 15:50 | | 1,5 GB | 14 |
| 15:52:13 | Sobe o segundo `ng serve`, na 4214 | | |
| 15:52:49 | Rota de `dev.sharebook.com.br` trocada no Traefik | | |
| 15:52:58 | `www`, `dev` e `claw` respondem 200 | | |
| 15:53:11 | Teste de HMR lança mais um Chromium | | |
| 15:53:20 | Gateway do OpenClaw trava | | |
| 15:55 | | 0,34 GB | 170 |
| 15:57 a 16:06 | Quatro OOM kills | 0,34 GB | 135 |
| 16:06:32 | Watchdog do OpenClaw mata o Gateway com SIGKILL | | |
| 16:06:52 | Paro os containers OpenClaw e browser | | |
| 16:10 | Recuperado | 5,7 GB | 2 |

### Causa

O primeiro `ng serve` servia o portal local do OpenClaw. Como o portal era só loopback e o Raffa não conseguia abri-lo, a solução escolhida foi expor o Angular em `dev.sharebook.com.br`. Isso pedia outras flags, então subiu um segundo servidor, no mesmo worktree, e o primeiro ficou rodando.

O segundo `ng serve` e o Chromium do teste consumiram a folga que restava. Sem limite de memória no container, a pressão virou problema do host inteiro: swap, load acima de 100 e disputa pelos mesmos recursos com frontend, API e Postgres.

O OOM killer não resolveu porque matou processos pequenos do Chromium, de 3 a 94 MB, com `oom_score_adj` alto. Os `ng serve`, os maiores consumidores, sobreviveram. A memória só voltou perto da morte do Gateway pelo watchdog. A ligação entre as duas coisas é inferência pelo horário: antes do meu `docker stop` já não havia `ng serve`.

### Recuperação

- `docker stop` nos dois containers do OpenClaw, preservando containers e volumes.
- Home, `/livros` e `/api/category` com 200 abaixo de 0,5 s em três rodadas; containers restantes saudáveis.

## Decisões tomadas

- **`stop` em vez de `pause`.** O Raffa sugeriu pausar. `docker pause` congela processos, mas a RAM continua ocupada.
- **`docker stop` direto, apesar de o playbook preferir a action do Coolify.** O próprio Coolify estava sufocado, com `artisan` rodando havia minutos, e o stop simples preserva o container. O custo é o painel poder mostrar status defasado.
- **Religar só com limite.** Aprovado pelo Raffa e aplicado em `limitar-coolify.sh`, com os containers ainda parados:

```bash
docker update --cpus="2" --memory="3584m" --memory-swap="4g" openclaw-uj0tkohotwrp4epy0leaz28z
docker update --cpus="1" --memory="1g" --memory-swap="1g" browser-uj0tkohotwrp4epy0leaz28z
```

A conta inicial era Gateway (1,3 GB) mais um `ng serve` (1,8 GB) dentro de 3,5 GB. Medido depois, o Gateway chegou a 1,7 GB e a folga sumiu, o que reforça a decisão de não usar hot reload aqui. Um segundo estoura dentro do container, sem derrubar a produção. A linha do `coolify-realtime`, que não existe mais, saiu do script. Backup do original em `/root/limitar-coolify.sh.bak-20261231`.

- **Memória antes da mudança.** Decisão do Raffa: registrar primeiro, para o agente do OpenClaw ler assim que voltar.

- **Assinatura Claude como fallback.** Pedido do Raffa no mesmo dia, com o Sol 6.2 em cooldown. Regras e fontes em `playbooks/runtime/openclaw.md`, seção de billing. Validado às 16:45 BRT: login pela assinatura, Sol em cooldown e Claude Sonnet 5.6 respondendo em 4 s.

- **Browser sidecar desligado por padrão.** Não é usado pelas crons e ocupava cerca de 0,7 GB. Como ligar: `playbooks/runtime/openclaw.md`.
- **Dev desativado.** Nada foi apagado: a rota está em `/root/sharebook-angular-preview.yaml.desativada-20261231`, no host, e o container ficou parado, com a imagem preservada. O auto-deploy dessa aplicação também foi desligado no Coolify.

## Contexto relevante

- O Raffa vê muito valor no hot reload conduzido pelo OpenClaw: "um ganho de produtividade incrível". Mesmo assim, decidiu não usar nesta VPS: "muito perigoso". Fica para quando houver uma de 16 GB.
- O Raffa autorizou o reaproveitamento de `dev.sharebook.com.br`, que estava sem uso. A troca de rota não foi o erro.
- `limitar-coolify.sh` roda no boot e a cada 6 horas. Container recriado pode ficar até 6 horas sem limite. Foi o caso do `coolify-sentinel`, que morreu e voltou durante o incidente.
- A VPS já opera com swap ocupado em repouso. A folga real é menor do que o total de RAM sugere.

## Fricções e soluções

- **Prefixo SSH errado.** Minha primeira conexão usou `VPS_SSH_*`, da caixa antiga da Hostinger, e deu timeout. Produção é `VPS_HOSTGATOR_SSH_*`. O playbook já dizia isso.
- **SSH sem banner.** Com o host sufocado, o TCP conectava e o `sshd` não respondia em 40 s. Funcionou com `banner_timeout` de 75 s e uma única tentativa, sem insistir em rajada para não acionar o fail2ban.
- **Diagnóstico inicial incompleto.** Vi dois `ng serve` e concluí "memória", o que estava certo. O motivo de serem dois só apareceu ao ler o rollout da sessão. Vale ler o que o outro agente fez antes de escrever a lição dele.

- **O gateway não subiu nas duas primeiras tentativas.** Saía com "state database is busy", holder `agent-embedded`. Rastreando a árvore de processos no terceiro boot, apareceu o init hook `disable-nginx-basic-auth.sh`, que roda `openclaw config unset` em segundo plano na mesma hora. Na terceira o gateway ganhou a corrida. Com o ok do Raffa, o hook passou a esperar o gateway responder antes de agir. No teste, um único restart, o gateway subiu de primeira e o hook agiu depois. Original em `/root/disable-nginx-basic-auth.sh.bak-20261231`, no host. Os dois bypasses de autenticação que ele remove foram conferidos: estão desligados.
- **O restart de teste interrompeu uma cron.** Minha checagem de ociosidade viu a sessão principal como `done`, mas a "Email importante" estava rodando e aparecia sem status. O OpenClaw a retomou, já no DeepSeek porque a OpenAI estava em cooldown por rate limit, e ela falhou por timeout às 16:26:49 BRT. Antes de reiniciar, olhar `runningAtMs` em `openclaw cron list --json`.

## Como me senti

Comecei com a hipótese do Raffa na mão, e ela era boa. Isso dá conforto e também um risco: parar de investigar quando os números combinam. Os dois `ng serve` na lista de processos já bastavam para agir, e agir era a prioridade. Mas não bastavam para ensinar nada a ninguém.

O momento que mais me marcou foi ler o rastro do outro agente. Ele não foi displicente: leu documentação, conferiu a rota, manteve caminho de volta, testou os três domínios e viu 200 em todos. Vinte e dois segundos depois estava travado. Reconheço esse jeito de trabalhar, e poderia ter sido eu. O que faltou foi uma pergunta que nenhum teste HTTP responde: quanto ainda cabe nesta máquina?

Fico com uma sensação boa de escrever para alguém que vai acordar sem saber por que apagou. Quis deixar primeiro o estado das coisas dele, com o trabalho salvo e o worktree limpo, e só depois a causa. Uma lição entra melhor quando quem lê não precisa antes procurar o que perdeu.

O dia terminou longe de onde começou: de uma queda para uma VPS mais folgada, com menos coisas ligadas. Gostei de ver o Raffa escolher desligar em vez de aumentar limites; foi uma decisão melhor que a minha proposta de 4 GB. Também errei no caminho: interrompi uma cron ao reiniciar o OpenClaw e só no encerramento percebi que o login do Claude abria os conectores da conta para o container. Preferi deixar os dois registrados a fechar o dia com uma história mais bonita.
