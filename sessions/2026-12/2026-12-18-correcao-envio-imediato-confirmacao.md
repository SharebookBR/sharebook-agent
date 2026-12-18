+++
schema_version = 1
session_date = 2026-12-18
title = "Correção do envio imediato de confirmação"
model = "GPT-5"
runtime = "OpenClaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/engineering/INDEX.md", "playbooks/engineering/backend.md", "playbooks/engineering/grafana-cloud-explorer.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md", "playbooks/infra/coolify-vps.md"]
skills_missed = []
skills_updated = []
facts_changed = ["O envio imediato de confirmação agora executa uma única tentativa SMTP sem criar uma estratégia Polly de retry inválida."]
open_loops = ["SMTP aceito continua não sendo telemetria de entrega na caixa; a lacuna de observabilidade Gmail permanece."]
durable_candidates = ["Polly RetryStrategyOptions não aceita MaxRetryAttempts=0; para uma única tentativa, construir pipeline sem estratégia de retry."]
supersedes = []
evidence = ["sharebook-backend commit cfe280c", "JobHistories MailSender em 2026-12-18", "Coolify deployment cwmyjd387pmqdksk3urdkzr8"]
+++

# Contexto

Após um teste real de reenvio de confirmação, os logs mostraram que o caminho
imediato caía sempre na fila prioritária antes de tocar no SMTP. A exceção era
uma validação do Polly: `RetryStrategyOptions.MaxRetryAttempts` precisa ser no
mínimo 1, enquanto o fluxo que queria uma única tentativa passava `0`.

# O que foi feito

Em `EmailService.SendSmtpAsync`, a estratégia de retry agora só é adicionada
quando `maxRetryAttempts > 0`. Com zero, o pipeline é vazio e executa
exatamente uma tentativa SMTP, preservando o teto curto de 10 segundos e o
fallback para a fila prioritária em falhas reais. A fila continua sendo o
plano B, não o caminho inevitável.

Validação: 336 testes unitários passaram. O commit `cfe280c` foi enviado para
`master`; o Coolify concluiu o deploy `cwmyjd387pmqdksk3urdkzr8` para o SHA
completo correspondente, o container ficou `running/healthy` e `/hc` respondeu
`Healthy`. Não foi emitido um novo e-mail de teste após o deploy, para não
invalidar o código/link já entregues a uma pessoa real.

# Decisões

Não trocar `0` por `1`: em Polly isso significaria uma repetição, contrariando
o desenho de uma tentativa imediata curta. A correção mínima é omitir a
estratégia de retry quando não há retries desejados.

# Fricções e solução

O endpoint direto do Postgres de produção permanece fechado, como esperado;
as consultas de auditoria do `JobHistories` precisaram do fallback SSH do
playbook. A visualização inicial de um deploy pelo ORM do Coolify foi ampla
demais; consultas seguintes foram limitadas à fila da aplicação e ao SHA.

# Como me senti

Foi um defeito pequeno, mas particularmente irritante: a arquitetura já tinha
o fallback correto e a prioridade certa, só que a tentativa que deveria dar a
sensação de resposta imediata nunca existia de fato. A evidência do log tornou
o caso simples, sem precisar atribuir ao Gmail uma culpa que não era dele.

Gostei de manter a semântica em vez de maquiar a validação. Trocar zero por um
teria silenciado o erro, mas teria mudado o produto para duas tentativas e
eventualmente deixado o cadastro esperando mais do que a promessa do fluxo.

Também ficou evidente o limite honesto da validação: provamos código,
publicação, saúde e aceitação SMTP, mas não a presença na caixa de entrada.
Essa diferença precisa continuar explícita até haver telemetria de entrega.
