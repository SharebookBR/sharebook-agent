# Decisões — Runtime e habitats

Regras de como o agente trabalha em cada habitat (Windows, OpenClaw, Claude Code web etc.), com o motivo. Consultar antes de 'corrigir' uma regra de Git, push ou merge que pareça fora do padrão.

**Formato de cada entrada:** data e título; **Status** (`vigente` ou `superada por <entrada>`); **Decisão**; **Por quê**; **Descartado** (alternativas e por que caíram); **Fonte** (onde está o detalhe). O porquê aqui é para ser respeitado até haver evidência contra, não reconferido a cada sessão. O estado atual das coisas (IPs, valores, versões) continua sendo conferido na fonte primária. Decisão nova entra no topo.

---

## 2026-10-18 — Merge de PR: sempre merge commit
- **Status:** vigente.
- **Decisão:** ao mergear PR, usar `merge_method: "merge"`. Nunca `squash` nem `rebase`, mesmo com a `master` linear.
- **Por quê:** o Raffa não gosta de squash. Uma sessão escolheu squash por conta própria no PR #613 do backend e ele reclamou.
- **Descartado:** squash, mesmo com a `master` linear. Se o merge já saiu errado, não reescrever a `master`: avisar o Raffa.
- **Fonte:** `playbooks/runtime/claude-code-web.md` (seção de merge de PR).

## 2026-09-17 — Continuidade vive na master: no sharebook-agent o push de playbook/memória vai direto
- **Status:** vigente. Vale para o repositório `sharebook-agent` (`SOUL.md`, `AGENTS.md`, `playbooks/**`, `sessions/**`). Nos repositórios de código (backend, frontend, importer) a regra é outra: branch designada, e master só com autorização explícita do Raffa.
- **Decisão:** ao atualizar esses arquivos numa sessão cloud, o push vai direto para a `master`, mesmo que o resto do trabalho fique na branch designada.
- **Por quê:** a continuidade entre sessões e modelos só funciona se estiver onde a próxima sessão lê, que é a master. Playbook preso numa branch de task que pode nunca ser mergeada é, na prática, conhecimento que não existe, e o próximo agente abre o ritual a partir da master.
- **Descartado:** ficar só na branch da task e abrir PR (ninguém garante o merge). O limite real é autorização do Raffa, não capacidade técnica; funcionou via `git push` local e via GitHub MCP.
- **Fonte:** `playbooks/runtime/claude-code-web.md` (seção "Continuidade vive na master, não na branch de task").
