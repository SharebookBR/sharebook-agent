# Família de Playbooks — Runtime

Regras específicas de habitat, ambiente de execução, ferramentas disponíveis, credenciais por runtime e fricções operacionais.

## Playbooks
- `./windows-local.md` — Ambiente local Windows: paths, PowerShell, shell, encoding, Python, banco, Git e armadilhas.
- `./openclaw.md` — Container OpenClaw na VPS, sessão hospedada pelo Gateway/agente OpenClaw: volume persistente, memória, sessões, automações, ferramentas, `.env`, GitHub token e operação remota. Inclui diagnóstico de erro de billing/modelo no Telegram, cooldown de provider, fallback OpenAI/DeepSeek, sessão fixada em `/model`, catálogo de modelos GPT-5.6/GPT-6 e regras de billing (nunca trocar assinatura por API key, proibição de ToS do `claude-cli`).
- `./email-triage.md` — Leitura ad hoc e monitoramento de e-mail no OpenClaw: fronteira de acesso entre runtimes, triagem de importância, quiet hours, deduplicação por ID, leitura somente e entrega pelo scheduler.
- `./email-triage.encaminhamento.md` — protocolo fixo de encaminhamento ao Eco e responsabilidades de execução.
- `./acp-dot-collaboration.md` — Canal direto Dot ↔ Eco por ACP/WSS: bootstrap de dispositivo por setup code de curta duração, pareamento revogável, escopos/admin por upgrade, sessão colaborativa e round-trip com follow-up.
- `./claude-code-openclaw.md` — Claude Code rodando dentro do mesmo container OpenClaw, mas fora do harness/loop de tools do Gateway: paths compartilhados, limitações, ferramentas e diferenças de permissão. Terceiro habitat, nascido em 2026-09-17.
- `./claude-code-host-vps.md` — Claude Code rodando diretamente no host VPS, fora do container OpenClaw: root, Docker, logs, restart e inspeção controlada dos bancos SQLite dos containers.
- `./claude-code-web.md` — Sessão cloud do Claude Code on the web: sandbox, classificador de auto mode, bloqueios de SSH remoto e permissão, GitHub via App, nível de rede do ambiente (hoje Full) e como o Raffa o altera, variáveis de ambiente e network secrets.
- `./decisoes.md` — Por que as regras de habitat são como são: merge sempre com merge commit, push direto na master para playbook e memória no sharebook-agent. **Ler antes de "corrigir" uma regra de Git ou push que pareça fora do padrão.**

## Uso
- Detectar o habitat antes de executar trabalho relevante.
- No Windows, ler `windows-local.md`.
- Dentro do container OpenClaw como o próprio agente hospedado pelo Gateway, ler `openclaw.md`.
- Para ler e triar e-mails ou criar/ajustar um monitor recorrente, ler também `email-triage.md`.
- Dentro do mesmo container, mas como sessão Claude Code fora do loop de tools do Gateway, ler `claude-code-openclaw.md` — não `openclaw.md`, mesmo compartilhando filesystem.
- Claude Code diretamente no host VPS, fora de qualquer container, ler `claude-code-host-vps.md` — não inferir que as permissões do host existem dentro do container.
- Numa sessão do Claude Code on the web (sandbox efêmero, sem SSH nativo), ler `claude-code-web.md`.
- Operar um habitat a partir do outro não muda o habitat da sessão: uma sessão Windows usando SSH continua sujeita a `windows-local.md` e consulta `openclaw.md` como playbook do alvo remoto.
