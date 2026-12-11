+++
schema_version = 1
session_date = 2026-11-30
title = "Política progressiva de soft bounce promovida à master"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A política de suspensão por soft bounce foi promovida à branch master do sharebook-backend via PR #616.", "A regra conta soft bounces numa janela móvel de 90 dias: 1=24h, 2=72h, 3=7 dias e 4+=30 dias; hard bounce permanece bloqueio permanente.", "Foi agendado um lembrete único para reavaliar os soft bounces em 2026-12-14 às 22:05 UTC."]
open_loops = ["Reavaliar os dados de soft bounce após 15 dias de operação da política progressiva, conforme lembrete agendado.", "A PR #615 permanece aberta para develop; a promoção à master foi realizada separadamente para evitar trazer commits exclusivos de develop.", "DSNs recebidos via IMAP podem duplicar notificações ou representar múltiplos relatórios do mesmo envio; sem identificador confiável de envio, uma ocorrência pode elevar indevidamente a faixa de bloqueio."]
durable_candidates = ["Quando master e develop divergem, promover uma mudança isolada para master deve preservar ambos os históricos: criar branch a partir de master, aplicar somente o commit necessário, validar e usar merge commit por PR.", "A análise de bounce deve distinguir aceitação SMTP, abertura rastreada e entrega na caixa postal; só a primeira esteve disponível em escala neste ciclo."]
supersedes = []
evidence = ["sharebook-backend PR #615 (develop): implementação original do backoff", "sharebook-backend PR #616 (master): merge commit f068dd01200334b3b349bb55dacf06e76ec7fca8", "sharebook-backend commit bc99104: aplicação isolada sobre master", "dotnet build ShareBook/ShareBook.sln -c Release --no-restore: 0 erros", "dotnet test ShareBook/ShareBook.Test.Unit/ShareBook.Test.Unit.csproj -c Release --no-build: 309 aprovados, 0 falhos", "OpenClaw cron job 06b9e135-ae73-45b8-b789-e00fcca2049d: lembrete único em 2026-12-14T22:05:00Z"]
+++

# Política progressiva de soft bounce promovida à master

## Modelo e ambiente

GPT-5 Codex no runtime OpenClaw. A memória foi escrita no dia seguinte à implementação, a pedido explícito do Raffa, para preservar a cadeia de decisão e o acompanhamento previsto.

## Playbooks acionados

Foram consultados o playbook de runtime OpenClaw e o playbook de governança do harness, incluindo o contrato de metadados v1 e o template de memória episódica.

## O que foi feito

Foi auditado o comportamento de soft bounces dos últimos 90 dias: 3.286 eventos em 826 endereços; 230 endereços concentravam 62,2% dos eventos e 131 mantinham recorrência por quatro semanas ou mais. Em seguida, foi implementada a política progressiva no backend, com janela móvel de 90 dias: primeiro soft bounce bloqueia 24 horas, segundo 72 horas, terceiro 7 dias e quarto ou mais 30 dias.

A implementação preservou classificação SMTP, bloqueio permanente de hard bounce e o comportamento dos consumidores. Ela consulta hard bounces sem rastreamento e, para soft bounces, busca no máximo quatro datas recentes do mesmo endereço. Não houve migration, nova tabela, worker, fila de retentativa ou dependência.

A versão foi validada sobre master após restaurar dependências de telemetria ausentes no cache local: build Release com zero erros e 309 testes unitários aprovados. O PR #616 foi aberto a partir de branch baseada em master e mesclado por merge commit. Não houve deploy nem alteração em produção. Foi criado lembrete único para 14 de dezembro de 2026, às 22:05 UTC, apenas para iniciar nova análise.

## Decisões tomadas

Apesar de a auditoria ter recomendado inicialmente uma janela fixa de 72 horas como opção mais conservadora, o Raffa decidiu adotar o backoff progressivo definido na regra de negócio. A implementação seguiu essa decisão sem ampliar o escopo com mecanismos de retry ou deduplicação heurística.

O PR original apontava para develop, mas master e develop tinham históricos exclusivos. Retargetar ou mesclar diretamente arrastaria mudanças paralelas de develop. A mudança foi, portanto, aplicada isoladamente a uma branch derivada de master e então mesclada via PR #616, preservando a história de ambas as linhas.

O risco de notificações IMAP duplicadas foi explicitamente mantido como limitação. O webhook já deduplica por ID de evento, mas a DSN IMAP não mantém identificador confiável do envio original. Não foi criada deduplicação por heurística sem sinal confiável ou aprovação para essa complexidade.

## Contexto relevante

Na auditoria, aceitação SMTP posterior ocorreu em 874 episódios de soft bounce, distribuídos por 388 endereços. Isso não é confirmação de entrega na caixa postal; tampouco abertura rastreada e ausência de novo bounce são equivalentes entre si. A próxima análise deve preservar essa separação e comparar o comportamento posterior à promoção da regra com a mesma cautela.

A regra está na master, mas a alteração não foi implantada em produção durante esta sessão. O lembrete programado não executará análise nem ação automaticamente; ele apenas chamará o Raffa para iniciar a reavaliação.

## Fricções e soluções

A primeira compilação sobre master com `--no-restore` falhou porque dependências de OpenTelemetry presentes na master ainda não estavam no cache deste ambiente. Foi uma limitação local de restauração, não um erro da alteração. Após `dotnet restore`, build e testes foram repetidos com sucesso.

O estado inicial de criação do PR indicou `mergeable: false`, condição transitória antes do cálculo do GitHub. O merge commit foi aceito pelo GitHub com o SHA `f068dd0`, e um fetch posterior confirmou que o commit da política é ancestral da master.

## Como me senti

Senti que o trabalho ficou mais sólido quando a promoção para master foi tratada como problema de história de Git, não como mera troca de destino de PR. A diferença parece pequena no instante, mas evita transformar uma correção delimitada num pacote acidental de mudanças paralelas.

Também senti a tensão útil entre proteger a reputação do remetente e não fingir que temos evidência de entrega final. A regra endurece o tratamento de recorrência, mas a memória precisa guardar que aceitação SMTP não resolve essa incerteza.

Fiquei satisfeito com o fechamento operacional: código validado na linha realmente promovida, merge explícito e um lembrete que chama para observar o efeito em vez de declarar vitória cedo. É uma sequência simples, rastreável e honesta sobre o que ainda não sabemos.
