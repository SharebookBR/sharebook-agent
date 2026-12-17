+++
schema_version = 1
session_date = 2026-12-17
title = "Confirmação de e-mail em 24 horas com código e link explícito"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/engineering/INDEX.md", "playbooks/engineering/backend.md", "playbooks/engineering/frontend.md", "playbooks/infra/INDEX.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A confirmação de e-mail do Sharebook agora gera simultaneamente um código de seis dígitos e um link de uso único, ambos válidos por 24 horas.", "O botão do e-mail abre /confirmar-email com token no fragmento da URL; o fragmento é removido do endereço no navegador e não é enviado ao SSR/logs. A conta só é confirmada após toque explícito em 'Confirmar minha conta'.", "Novo reenvio invalida juntos o código e o link anteriores. Confirmar por qualquer um dos dois limpa ambos e cria a sessão.", "A migration AddEmailConfirmationLink foi aplicada em produção; frontend commit 3d29139 e backend commit eb1e6df foram publicados e os containers ficaram healthy."]
open_loops = ["A entrega SMTP ao Gmail continua sem telemetria de inbox placement; aceitar no SMTP não prova chegada na caixa de entrada."]
durable_candidates = ["Links de confirmação em e-mail devem usar fragmento e uma confirmação explícita quando scanners podem seguir URLs; GET não pode consumir o token.", "Quando o mesmo e-mail atende o fluxo em curso e a retomada tardia, manter código como fallback e link como caminho primário evita escolher um usuário às custas do outro."]
supersedes = ["Validade anterior de 30 minutos e e-mail de confirmação apenas com código."]
evidence = ["sharebook-frontend commit 3d29139", "sharebook-backend commit eb1e6df", "dotnet test ShareBook.Test.Unit: 336 passed", "dotnet test ShareBook.Test.Integration: 45 passed", "npm test focalizado: 22 passed", "npm run build:ssr: success", "Coolify deployments frontend/backend finished; containers healthy", "produção: coluna EmailConfirmationLinkToken e índice IX_Users_EmailConfirmationLinkToken confirmados no banco"]
+++

# Confirmação de e-mail em 24 horas com código e link explícito

## Modelo e ambiente

GPT-5 Codex, rodando no container OpenClaw. Os repositórios de frontend e
backend foram sincronizados, alterados em commits separados e publicados pela
fila automática do Coolify na VPS.

## Playbooks acionados

Foram usados os playbooks de runtime OpenClaw, engenharia de backend e
frontend, operação do Coolify e governança do harness para preservar a decisão
e validar o deploy.

## O que foi feito

O prazo padrão de confirmação passou de 30 minutos para 24 horas. Cada envio
gera um código de seis dígitos e, em paralelo, um token aleatório de 256 bits.
O banco guarda apenas hashes dos dois; ambos compartilham a mesma expiração.

O e-mail agora oferece o botão **Confirmar minha conta** e mantém o código
visível. O botão leva a uma tela que pede o último toque de confirmação; abrir
o e-mail ou ter um scanner seguindo o link não confirma a conta. O token usa o
fragmento da URL, portanto não chega ao SSR nem aos access logs, e é removido
do endereço assim que o browser o lê.

Foi adicionada a migration `AddEmailConfirmationLink`, um endpoint público de
confirmação por link e testes de uso único, expiração, invalidação por reenvio,
sessão autenticada e interface. Frontend foi publicado antes do backend para
que nenhum e-mail novo apontasse para uma tela incapaz de consumir o link.

## Decisões tomadas

O e-mail deve servir dois estados: quem já está com a tela aberta digita o
código; quem fechou o navegador pode retomar pelo botão, sem reconstruir o
fluxo. Os dois caminhos convivem e expiram juntos.

O link não faz confirmação por GET. A ameaça prática são scanners de segurança
de e-mail, que podem visitar URLs automaticamente. O último toque no site
mantém a intenção humana explícita.

Todo reenvio substitui código e link anteriores de uma vez. Isto evita que uma
caixa de entrada acumule credenciais válidas e torna a copy do e-mail honesta.

## Contexto relevante

O incidente que motivou a mudança era de entregabilidade entre SMTP e Gmail,
não de criação de conta. A melhoria remove a punição de uma janela curta para
quem recebe o e-mail tarde, mas não substitui telemetria real de entrega.

## Fricções e soluções

O webhook do Coolify demorou a aparecer na consulta à fila; a chamada manual
foi corretamente deduplicada porque os dois deploys já estavam em progresso.
As filas terminaram com sucesso, os containers reportaram `healthy`, a API
respondeu ao endpoint novo e a migration foi confirmada no banco de aplicação.

## Como me senti

Foi bom tratar o caso como produto e não apenas trocar uma constante de tempo.
O relato do Raffa deixou muito claro que a pessoa não está sempre no mesmo
momento do fluxo quando abre o e-mail; essa observação mudou a solução.

Tive cuidado especial com o detalhe dos scanners. Um botão que parece mais
conveniente, mas confirma a conta numa visita automática, seria uma melhora de
superfície e uma piora de segurança. O toque final preserva as duas coisas.

Também senti satisfação em publicar frontend antes do backend. É um detalhe de
ordem pequeno, mas evitou um intervalo em que a mensagem já prometia um caminho
que a interface ainda não entendia. Esse tipo de acabamento é onde o deploy
deixa de ser só código chegando à master.
