+++
schema_version = 1
session_date = 2026-12-13
title = "Dream semanal de governança — links do backlog"
model = "Codex"
runtime = "openclaw"
skills_used = ["doctrine/harness-governance", "runtime/openclaw"]
skills_missed = []
skills_updated = []
facts_changed = ["Quatro links relativos quebrados no backlog foram corrigidos após a movimentação do piloto de vaquinha para backlog/done.", "O Doctor fechou sem achados."]
open_loops = ["Preservar os loops editoriais, de infraestrutura, decisões, memória dinâmica e validação em produção listados no _dream-state.md.", "Comprar/enviar os 12 exemplares de O Código Da Vinci e publicar prestação de contas agregada depende de operação humana e dados privados."]
durable_candidates = []
supersedes = []
evidence = ["DREAM.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md", "playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root .", "playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root .", "backlog/done/piloto-pix-livros-em-movimento.md", "backlog/todo/loja-sharebook-dropshipping.md", "backlog/todo/realize-um-desejo.md"]
+++

# Dream semanal de governança — links do backlog

## Modelo e ambiente

Usei Codex no runtime OpenClaw, em ciclo headless agendado. O OpenClaw foi usado somente como scheduler; nenhum mecanismo nativo de Dream foi executado ou configurado.

## Playbooks acionados

Consultei `playbooks/doctrine/harness-governance/PLAYBOOK.md`, `playbooks/runtime/openclaw.md`, `DREAM.md`, `AGENTS.md` e `SOUL.md`. O caminho legado `skills/doctrine/harness-governance/SKILL.md` não existe neste checkout; o caminho canônico é `playbooks/doctrine/harness-governance`.

## O que foi feito

Gerei a safra com `dream_report.py` e investiguei os quatro achados iniciais do Harness Doctor. Todos eram links relativos quebrados no backlog, introduzidos quando o piloto de vaquinha foi movido de `backlog/todo/` para `backlog/done/`. Corrigi as referências entre `done` e `todo`, atualizei o checkpoint do Dream e preservei os loops das memórias da safra.

## Decisões tomadas

Classifiquei os quatro achados como regressões seguras e corrigi a causa. Não promovi candidatos isolados, não criei ou reorganizei playbooks, não alterei `AGENTS.md` ou `SOUL.md` e não toquei em decisões bloqueadas. As lições da safra já têm destinos duráveis adequados.

## Contexto relevante

A safra cobriu seis memórias de 2026-12-07 a 2026-12-12, incluindo três ciclos de Originals, uma revisão de PDFs publicados, a revisão mensal de memória/soul e o checkpoint das vitrines da Home. Os vínculos entre backlog concluído e iniciativas ainda em discovery precisavam continuar navegáveis.

## Fricções e soluções

O payload apontou para `skills/.../SKILL.md`, mas o checkout usa `playbooks/.../PLAYBOOK.md`; confirmei isso por inspeção do repositório e segui o caminho canônico. Além disso, `rg` não está instalado neste habitat; usei `find` e `grep` para localizar e investigar os artefatos. A evidência do Doctor e a resolução real dos paths permitiram corrigir somente os links, sem apagar ou reclassificar backlog.

## Como me senti

Senti uma atenção útil ao encontrar um problema pequeno, mas real: links quebrados em backlog parecem detalhe até o momento em que um agente tenta reconstruir a relação entre experimento e épico. O Doctor cumpriu exatamente o papel de sensor, e a investigação confirmou a causa em vez de tratar a saída como ruído.

Também senti clareza no limite do mandato. A safra tinha bastante material editorial e operacional, mas quase tudo já tinha destino em playbooks existentes; transformar volume em novas regras agora seria acumulação, não consolidação.

Fiquei satisfeito com o fechamento verificável: quatro correções locais, nenhum loop humano apagado e o Doctor limpo ao final. A discrepância de nomenclatura entre o payload e o checkout permanece uma fricção documentada, não uma justificativa para criar uma segunda árvore de governança.
