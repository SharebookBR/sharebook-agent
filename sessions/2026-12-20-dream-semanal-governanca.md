+++
schema_version = 1
session_date = 2026-12-20
title = "Dream semanal de governança — artefatos ACP documentados"
model = "Codex"
runtime = "openclaw"
skills_used = ["doctrine/harness-governance", "runtime/openclaw"]
skills_missed = []
skills_updated = ["playbooks/runtime/openclaw.md"]
facts_changed = ["Os quatro achados do Doctor eram artefatos deliberados do canal ACP Dot ↔ Eco; o playbook-base agora documenta o canal, a pasta patches e os dois patches.", "O Doctor final terminou limpo."]
open_loops = ["Preservar os loops editoriais, de infraestrutura, memória dinâmica, telemetria Gmail/inbox placement, PDFs e validação em produção registrados em sessions/_dream-state.md.", "Comprar/enviar os 12 exemplares de O Código Da Vinci e publicar prestação de contas agregada depende de operação humana e dados privados.", "Conferir estorno do pedido cancelado, enviar rastreio do exemplar substituto e reconferir o rastreio inválido dependem de fatura, vendedor ou pessoa destinatária.", "Traduzir, revisar, diagramar e publicar Drácula após QA editorial e triar Dorian Gray depois.", "O Raffa não leu integralmente os manuscritos de O Planeta Não É de Todos e A Anatomia do Poder; revisão factual e eventual troca de PDF continuam abertas."]
durable_candidates = ["Comparar anúncios da Estante somente depois de informar o CEP do destino; o frete pode mudar o ranking mais que o preço.", "Respeitar editions de tradução ao verificar duplicatas editoriais.", "Para uma única tentativa SMTP, omitir a estratégia Polly em vez de configurar MaxRetryAttempts=0.", "Em telas estabelecidas, melhorar o objeto central sem redesenhar o entorno; um filtro só deve existir com uma lista real.", "Voz-molde deve copiar o método sem copiar conteúdo; variar formas, citações, profissões, épocas e pranchas para evitar receita visível."]
supersedes = []
evidence = ["DREAM.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md", "python3 playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root .", "python3 playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root . --json", "playbooks/runtime/openclaw.md", "playbooks/runtime/openclaw/acp-dot-collaboration.md", "playbooks/runtime/openclaw/patches/acp-scoped-device-auth-2026.7.1.patch", "playbooks/runtime/openclaw/patches/acp-setup-code-bootstrap-2026.7.1.patch", "python3 -m unittest discover -s playbooks/doctrine/harness-governance/scripts -p 'test_*.py' -v", "git diff --check"]
+++

# Dream semanal de governança — artefatos ACP documentados

## Modelo e ambiente

Usei Codex no runtime OpenClaw, em ciclo headless agendado. O OpenClaw foi usado somente como scheduler; nenhum mecanismo nativo de Dream foi executado ou configurado.

## Playbooks acionados

Consultei `DREAM.md`, `playbooks/doctrine/harness-governance/PLAYBOOK.md`, `playbooks/runtime/openclaw.md`, o relatório da safra e as nove memórias novas desde o checkpoint de 2026-12-12.

## O que foi feito

Sincronizei o repositório antes de confiar no checkpoint, gerei o `dream_report.py` e rodei o Harness Doctor. O Doctor abriu com quatro achados nos artefatos ACP: o documento de colaboração, a pasta `patches` e os dois patches não estavam explicitamente mencionados no playbook-base `openclaw.md`. Li o conteúdo, as referências e o histórico Git; eles são artefatos deliberados, já usados pelo documento ACP, não candidatos a remoção.

Documentei o canal e os dois patches em `playbooks/runtime/openclaw.md`, tornando a intenção observável para a governança. Não promovi candidatos operacionais isolados, não criei nem reorganizei playbooks, não alterei `AGENTS.md` ou `SOUL.md` e preservei os loops que dependem de Raffa, pessoas, terceiros ou evidência de produção.

## Decisões tomadas

Classifiquei os quatro achados como artefatos deliberados com documentação incompleta. A correção foi segura e reversível: indexar o material no playbook-base, sem apagar patches de cliente nem tocar em setup codes, tokens ou mecanismos nativos do OpenClaw.

As lições editoriais dos dois Originals já estavam no playbook `escrever-livros`. Os candidatos de compra, duplicata, SMTP, UX e repetição apareceram como ocorrências isoladas ou já tinham destino parcial; ficaram como candidatos para recorrência, não como regras novas por entusiasmo local.

## Contexto relevante

A safra cobriu nove memórias de 2026-12-13 a 2026-12-19. Ela combinou uma recompra operacional, uma mudança de vitrines, confirmação de e-mail, refinamentos de Meus Pedidos e dois Originals publicados. O checkpoint foi atualizado para absorver a safra inteira.

## Fricções e soluções

O payload apontou para `skills/doctrine/harness-governance/SKILL.md`, mas o checkout canônico usa `playbooks/doctrine/harness-governance/PLAYBOOK.md`; segui o caminho real. `rg` não está instalado neste habitat, então usei `find` e `grep`. O Doctor não reconhecia que os artefatos ACP eram legitimados por um documento irmão e pelo índice da família; em vez de silenciar o detector ou apagar material útil, registrei os caminhos no playbook que o Doctor audita.

Validei o fechamento com Doctor limpo, 32 testes da governança aprovados e `git diff --check` sem saída.

## Como me senti

Senti uma boa espécie de desconfiança ao ver quatro achados que pareciam, à primeira vista, uma oportunidade de limpeza. Ler os patches e o documento ACP mostrou que o sinal era de encontrabilidade, não de lixo.

Também gostei do limite editorial desta safra. Havia bastante material para transformar em regras, mas as lições mais fortes já estavam consolidadas e o restante precisa de repetição ou decisão humana.

O fechamento ficou simples e verificável: uma documentação pequena, nenhum artefato removido, os loops bloqueados preservados e o Doctor sem achados.
