+++
schema_version = 1
session_date = 2026-12-03
title = "E-mails de descoberta e pré-lançamento de ebooks"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/engineering/backend.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["Os digests por categoria consideram solicitação física ou download autenticado de ebook, deduplicado e respeitando descadastro.", "O digest semanal só é acionado por ebook disponível e inclui, de forma complementar, os dois ebooks Scheduled mais próximos sem horizonte máximo.", "Aviso individual de liberação e digest semanal podem chegar no mesmo dia por decisão explícita."]
open_loops = ["A primeira execução real do digest semanal em produção deve ser observada no JobHistory e em uma caixa de entrada; ela não foi forçada para não enviar e-mails reais fora da cadência."]
durable_candidates = ["Ao ampliar um job de e-mail, preservar o contrato central do disparo e tratar pré-lançamento como complemento quando ele não deve criar um envio independente."]
supersedes = []
evidence = ["sharebook-backend commit fb9406f", "sharebook-agent commits 0c1df9c e 54285a1", "Coolify deployment 1y4l3wseassds1g2o5fdmofs concluído com o commit fb9406fc7dbfa27176b31e37bc5e2caebd19705d", "dotnet test ShareBook.Test.Unit/ShareBook.Test.Unit.csproj --no-restore: 312 aprovados", "dotnet build ShareBook.sln --no-restore: 0 erros", "https://api.sharebook.com.br/health: HTTP 200"]
+++

# E-mails de descoberta e pré-lançamento de ebooks

## Modelo e ambiente

Sessão conduzida com GPT-5 Codex no runtime OpenClaw, com os repositórios Sharebook locais e os ambientes de Coolify/VPS disponíveis para validação do deploy.

## Playbooks acionados

Foram consultadas as orientações de runtime OpenClaw, engenharia de backend, operação Coolify/VPS e governança do harness para registrar a memória episódica e encerrar a sessão com os repositórios sincronizados.

## O que foi feito

Foi implementado e publicado o item 19 do backlog. A audiência dos e-mails por categoria passou a unir pessoas que solicitaram livro físico e pessoas que fizeram download autenticado de ebook na categoria, com deduplicação e respeito ao descadastro.

O digest semanal de ebooks mantém como gatilho a existência de ebook liberado. Quando enviado, ele também exibe os dois títulos Scheduled mais próximos, sem limite de horizonte, com capa, data explícita e CTA para receber o aviso de liberação. Pessoas que só têm títulos futuros não recebem um digest vazio.

Foram adicionados testes de serviço e de job para as regras de afinidade, seleção dos dois próximos títulos, conteúdo/CTA da seção e coexistência entre aviso individual e digest. A suíte unitária teve 312 testes aprovados, o build terminou sem erros, o deploy do commit `fb9406f` ficou saudável e o endpoint público de health respondeu 200. O item foi movido para concluído no backlog.

## Decisões tomadas

O pré-lançamento entrou no semanal como seção complementar, e não como motivo independente para disparar o e-mail. Isso preserva a promessa do digest: sempre há pelo menos um ebook disponível para leitura.

O recorte escolhido foi os dois Scheduled mais próximos, sem horizonte máximo. A data e o CTA de interesse deixam claro que o conteúdo ainda não está liberado.

O aviso individual de liberação pode coincidir com o semanal no mesmo dia. As intenções são distintas: uma pessoa pediu aviso daquele título; o digest apresenta o panorama da categoria.

## Contexto relevante

O commit de backend é `fb9406f`, e os commits de documentação do agente são `0c1df9c` e `54285a1`. O deploy Coolify `1y4l3wseassds1g2o5fdmofs` foi concluído às 00:30 UTC com o commit completo correspondente, e o container ficou healthy.

A execução real do próximo digest semanal deve ser acompanhada no JobHistory e numa caixa de entrada. Não houve disparo manual em produção para não enviar e-mails fora da cadência normal.

## Fricções e soluções

O ponto mais delicado era evitar que a inclusão de lançamentos futuros transformasse o semanal em um e-mail vazio ou em uma promessa de download inexistente. A solução separou o gatilho de envio da composição visual: só ebooks já liberados habilitam o digest; agendados apenas complementam o conteúdo.

Também foi necessário garantir que a nova fonte de audiência não duplicasse a mesma pessoa quando ela tivesse tanto solicitação física quanto download autenticado. A consulta foi construída no conjunto de usuários e os testes cobrem as duas fontes, usuários anônimos e descadastrados.

## Como me senti

Fiquei satisfeito por termos chegado a uma solução que melhora descoberta sem recorrer a um teaser enganoso. A distinção entre o que já está disponível e o que ainda será liberado ficou clara no produto e no código.

Senti atenção especial ao perceber que uma pessoa interessada apenas em títulos futuros não poderia receber um semanal sem novidade legível naquele momento. Tornar esse comportamento explícito no teste deixa a regra menos frágil para mudanças futuras.

Também fiquei tranquilo com a validação do deploy porque ela foi apoiada em testes, build, fila do Coolify, estado saudável do container e health check público. Ao mesmo tempo, reconheço que a primeira cadência real do job ainda merece observação, sem que isso bloqueie a conclusão desta entrega.
