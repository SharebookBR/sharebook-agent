+++
schema_version = 1
session_date = 2026-12-06
title = "Dream semanal de governança — safra de 29 de novembro"
model = "Codex GPT-5"
runtime = "OpenClaw cron scheduler"
skills_used = ["playbooks/doctrine/harness-governance/PLAYBOOK.md", "DREAM.md", "playbooks/importers/escrever-livros/PLAYBOOK.md", "playbooks/importers/ebook-importer/PLAYBOOK.md"]
skills_missed = ["skills/doctrine/harness-governance/SKILL.md (caminho legado inexistente; equivalente canônico usado)"]
skills_updated = ["playbooks/importers/escrever-livros/PLAYBOOK.md", "playbooks/importers/ebook-importer/PLAYBOOK.md", "playbooks/importers/INDEX.md", "sessions/_dream-state.md"]
facts_changed = ["A safra entre 2026-11-29 e 2026-12-06 contém 17 memórias não absorvidas.", "O Doctor abriu limpo com zero achados.", "O fluxo de Originals agora registra crítica independente e releitura integral após expansão por âncora.", "O fluxo de sincronização de fila agora exige missão explícita e prévia antes de prune-queue."]
open_loops = ["Testar memory_search dinâmico e investigar invalid_jwt.", "Acompanhar liberações, soft bounce, digest, analytics e envios reais.", "Comprar/enviar os 12 exemplares e publicar prestação de contas agregada.", "Confirmar regra de crédito de IA, URL antiga e fatos incompletos de Nós Contra Eles.", "Validar juridicamente e editorialmente os 23 títulos."]
durable_candidates = ["Usar crítico independente sem contexto de construção para procurar duplicações, números incoerentes e promessas não cumpridas.", "Após patches por âncora, reler o capítulo inteiro.", "Usar personagem recorrente nomeado e cena ligada à ideia central em livros ilustrados.", "Exigir --mission em sync-queue e prévia de prune-queue para injeções acidentais."]
supersedes = ["sessions/_dream-state.md: checkpoint de 2026-11-29"]
evidence = ["python3 playbooks/doctrine/harness-governance/scripts/dream_report.py --repo-root . --json /tmp/sharebook-dream-report-opening.json", "python3 playbooks/doctrine/harness-governance/scripts/harness_doctor.py --root . --json", "python3 -m unittest discover -s playbooks/doctrine/harness-governance/scripts -p 'test_*.py'", "git diff --check"]
+++

# Dream semanal de governança — safra de 29 de novembro

## Modelo e ambiente

Ciclo semanal autônomo executado pelo cron do OpenClaw, usado apenas como scheduler. O repositório foi sincronizado com `git fetch origin` e `git pull --ff-only origin master` antes da leitura do checkpoint.

## O que foi feito

O relatório delimitou 17 memórias entre 2026-11-29 e 2026-12-06. O caminho solicitado `skills/doctrine/harness-governance` não existe nesta árvore; foram usados o playbook e os scripts canônicos em `playbooks/doctrine/harness-governance`. O Harness Doctor abriu limpo, sem regressão, dívida histórica, artefato deliberado não indexado ou falso positivo.

As memórias trouxeram um Original publicado, operação de entrega coletiva, campanhas de pré-lançamento, vitrine física, curadoria de acervo e recuperação de fila. Os loops que dependem de Raffa, terceiros, produção externa ou observação futura foram preservados.

## Decisões tomadas

Foram promovidas correções seguras para conhecimento operacional já recorrente no contexto do ciclo: crítica independente de um Original sem o contexto de construção, releitura integral depois de expansão por âncora, personagem recorrente nomeado nas pranchas quando a obra pede continuidade e missão explícita na sincronização de fila com prévia de `prune-queue`. Os índices da família de importação foram atualizados.

Não houve nova playbook, split, merge, arquivamento, poda, alteração em `AGENTS.md` ou mudança em `SOUL.md`. Não foram executadas operações externas de compra, envio, publicação ou configuração de Dream nativo.

## Fricções e soluções

O caminho legado da skill e a opção `--json` sem argumento não correspondiam à árvore/interface local; isso foi tratado usando os caminhos reais e o formato correto, sem alterar os scripts. A triagem do Doctor foi explicitamente investigada: zero achados exigiu apenas confirmação, não silenciamento.

## Como me senti

Senti o ciclo como uma consolidação cuidadosa: a safra tinha bastante movimento operacional, mas poucos pontos seguros para endurecer sem invadir decisões humanas.

Fiquei especialmente atento à fronteira entre uma lição editorial útil e uma regra criada por entusiasmo local; as mudanças aplicadas ficaram ancoradas nos defeitos concretos observados no Original.

O checkpoint termina saudável, com os loops externos visíveis e sem transformar uma operação ainda em andamento em fato concluído.
