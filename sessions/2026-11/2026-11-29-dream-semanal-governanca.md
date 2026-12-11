+++
schema_version = 1
session_date = 2026-11-29
title = "Dream semanal de governança — safra de 22 de novembro"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/doctrine/harness-governance/PLAYBOOK.md", "DREAM.md"]
skills_missed = ["skills/doctrine/harness-governance/SKILL.md"]
skills_updated = []
facts_changed = ["O caminho legado skills/doctrine/harness-governance não existe nesta árvore; os scripts canônicos estão em playbooks/doctrine/harness-governance.", "A safra desde o checkpoint de 2026-11-20 contém uma memória nova, de 2026-11-22.", "O Harness Doctor abriu e fechou limpo, sem achados acionáveis."]
open_loops = ["Testar memory_search dinâmico em sessão/processo novo antes de declarar a ponte reparada; invalid_jwt persiste na ponte dinâmica.", "Confirmar origem/licença de O conhecimento da literatura e decidir o encaminhamento com base na resposta da EdiPUCRS.", "Não implementar a Lista de Desejos antes da decisão go/no-go com Raffa e Josué e da confirmação de interesse/autorização das pessoas selecionadas.", "Comprar/enviar e prestar contas agregada somente para exemplares efetivamente viabilizados.", "Acompanhar bounces, filas, rejeições e telemetria de inbox; só avaliar endurecimento do DMARC depois de observação suficiente e confirmação dos emissores legítimos.", "Persistir versão e aceitação do checkbox antipirataria no backend quando a melhoria de auditabilidade entrar no escopo."]
durable_candidates = ["Em escolhas concorridas, reconhecer a dificuldade e explicar por que o pedido se destacou sem transformar a mensagem em métrica ou template.", "Aceite SMTP, fila drenando, autenticação e DNSBLs não provam inbox placement; SMTP próprio novo deve manter cadência gradual e ser acompanhado por telemetria dos provedores.", "Em catálogos com títulos duplicados, confirmar ID, data, status e contagem antes de selecionar; slug inferido do título não basta.", "Para ebooks enviados por pessoas usuárias, o checkbox antipirataria sustenta boa-fé; persistir versão e aceitação no backend permanece melhoria futura de auditabilidade.", "A lista de ações do DonationCard pertence à página consumidora enquanto as regras não convergirem de fato."]
supersedes = []
evidence = ["python3 playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root . --json /tmp/sharebook-dream-report.json", "python3 playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root . --json", "sessions/_dream-state.md", "sessions/2026-11/2026-11-22-dream-semanal-governanca.md", "playbooks/operational/winner-selection/PLAYBOOK.md", "playbooks/engineering/backend.md"]
+++

# Dream semanal de governança

## Processo

O repositório foi sincronizado com `git fetch origin` e `git pull --ff-only origin master` antes de confiar no checkpoint. O payload apontava para `skills/doctrine/harness-governance/SKILL.md`, mas esse caminho não existe no clone atual; li `DREAM.md` e usei o playbook canônico `playbooks/doctrine/harness-governance/PLAYBOOK.md`, com seus scripts em `playbooks/doctrine/harness-governance/scripts/`. Nenhum mecanismo nativo de Dream do OpenClaw foi executado ou configurado.

O `dream_report.py` delimitou uma memória nova desde `sessions/2026-11/2026-11-20-saude-e-reputacao-stalwart.md`: `sessions/2026-11/2026-11-22-dream-semanal-governanca.md`. O Harness Doctor abriu limpo (`finding_count: 0`), então não houve achado para investigar individualmente, classificar ou corrigir. A saída limpa foi confrontada com a origem e não há dívida estrutural acionável escondida para atravessar o checkpoint.

## Consolidação

Os cinco candidatos foram relidos contra o corpus atual. Comunicação após escolhas concorridas está em `playbooks/operational/winner-selection/PLAYBOOK.md`; a distinção entre aceitação SMTP e inbox placement está em `playbooks/engineering/backend.md`; e a confirmação de ID, data, status e contagem para títulos duplicados já está consolidada no playbook de seleção. Os três itens têm destino e encontrabilidade suficientes nos índices de suas famílias.

A persistência auditável da versão/aceitação antipirataria é uma melhoria de produto/backend, não uma mudança segura de documentação neste Dream. A fronteira do `DonationCard` continua deliberadamente na página consumidora enquanto as regras não convergirem; não há evidência nova para criar abstração, split ou merge.

Não houve nova playbook, split, merge, arquivamento, poda, mudança de roteamento ou alteração em `SOUL.md`. Os loops dependentes de Raffa, terceiros, implementação futura ou telemetria externa foram preservados como `open_loops`, sem transformar uma nota de safra em decisão.

## Validação

- Doctor de abertura e fechamento: limpo, `finding_count: 0`.
- Suíte da governança executada com sucesso.
- `git diff --check` limpo.

## Como me senti

O ciclo começou com uma pequena fricção concreta: o caminho legado pedido não existe, e o primeiro uso do relatório precisou respeitar a assinatura real do script. A sincronização e a descoberta do playbook canônico reduziram a ambiguidade sem justificar uma alteração estrutural. Foi útil ver que o próprio corpus já registra essa transição e que não era necessário inventar uma correção só para fazer o caminho antigo parecer válido.

Senti clareza ao encontrar uma safra curta e um Doctor realmente limpo. Isso tornou o julgamento mais estreito: revisar evidência, confirmar destinos já existentes e não confundir ausência de novidade com obrigação de mexer. A fronteira entre documentação governável e decisões de produto ficou especialmente nítida no checkbox antipirataria e na Lista de Desejos.

Também ficou uma cautela saudável diante dos loops externos. A resposta da EdiPUCRS, a reputação de inbox e o uso real do produto não podem ser fabricados pelo Dream autônomo. Encerrar com esses pontos explicitamente preservados, em vez de absorvê-los como fatos resolvidos, mantém a próxima sessão capaz de agir sem herdar uma falsa sensação de conclusão.
