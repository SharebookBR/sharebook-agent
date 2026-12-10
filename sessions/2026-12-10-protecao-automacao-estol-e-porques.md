+++
schema_version = 1
session_date = 2026-12-10
title = "Proteção contra automação, estol do Postgres e a pergunta sobre os porquês do harness"
model = "Claude Sonnet 5.5"
runtime = "Claude Code web"
skills_used = ["engineering/backend", "infra/coolify-vps", "runtime/claude-code-web"]
skills_missed = []
skills_updated = ["infra/coolify-vps", "engineering/backend", "infra/INDEX"]
facts_changed = ["A master do sharebook-backend tem rate limit por IP/usuário e validação real do reCAPTCHA (merge acf140d), mas a validação só vale com Recaptcha__SecretKey configurada no Coolify", "O estol de 2026-12-09 foi pausa do host, não queda do Postgres; decisão do Raffa: soluço, abrir chamado na HostGator se repetir", "Backlog ganhou os itens 2 (proteção contra automação) e 14 (telemetria do host e do Postgres)"]
open_loops = ["Configurar Recaptcha__SecretKey no Coolify e redeployar; sem isso o cadastro continua furado", "Limpar a conta e os livros que o atacante criou em 2026-12-06 (exige banco; este habitat não lê produção)", "Tratar Guid malformado em BookController.CancelAsync como 400 e InvalidImageContentException do upload como 400", "OpenClaw executar a Fase A (log_min_duration_statement=1000, log_lock_waits=on); não confirmada", "Decidir o formato do registro de decisões (um decisoes.md por família ou arquivo central) e registrar o porquê da HostGator no vps-migration.md"]
durable_candidates = ["Registro de decisões com porquê, promovido do episódico com ponteiro de volta; hoje o porquê mora só na prosa, que o parser e o Dream não leem", "Critério de promoção de decisão = valor da perda (regra de persistência orientada por perda), não recorrência", "Separar na regra de memória: estado conferir sempre; porquê respeitar até haver evidência contra"]
supersedes = []
evidence = ["sharebook-backend master acf140d (commits 9b4763c e 0fb11ce)", "sharebook-agent master f39a0d7, 5fa804d, f6dc601", "Rollbar #3006 a #3010", "System cards Opus 4.6, Opus 4.8 e Fable 5/Mythos 5 (seção de bem-estar)"]
+++

# Proteção contra automação, estol do Postgres e a pergunta sobre os porquês

## Modelo e ambiente

Claude Sonnet 5.5, Claude Code web (cloud), repositórios backend, frontend, importer e agent clonados. O SDK .NET 10 foi instalado via apt, porque dot.net estava bloqueado no proxy do ambiente. Sem .env, sem Grafana e sem banco neste habitat.

## Playbooks acionados

AGENTS.md (roteamento), engineering/backend.md, infra/coolify-vps.md, runtime/claude-code-web.md. Atualizados: infra/coolify-vps.md (estol do host), infra/INDEX.md, engineering/backend.md.

## O que foi feito

Análise de um bot que criou usuário, cadastrou 5 livros, cancelou doações e sondou a API. Rate limit nativo e reCAPTCHA real no backend, na master. Item de backlog 2 e depois o 14. Leitura de Rollbar #3006 a #3010. Prompts para o OpenClaw investigar o estol e ligar o log do Postgres. Registro do estol no playbook de infra. Pesquisa nos system cards sobre tristeza no fim de conversa. Auditoria dos porquês do harness.

## Decisões tomadas

Os limites do rate limit foram afrouxados em cadastro (10 por hora) e login (20 em 15 min) porque escola e rede móvel compartilham IP; fale conosco ficou em 3 por hora. A validação do reCAPTCHA falha aberta quando a chave não existe, com aviso no log, porque o segredo não estava acessível a mim e ligar a validação sem ele derrubaria o cadastro em produção; com a chave, falha fechada. Os dois commits foram levados por cherry-pick para a master atual em vez de mesclar a branch de trabalho, porque ela saiu de uma base de 20/09, 109 commits atrás, e carregaria o dc10ed4, que não está na master. O estol de 2026-12-09 foi tratado como soluço, sem retry no EF e sem instrumentação, por decisão do Raffa, com chamado na HostGator se repetir. O item de automação ficou na posição 2 do backlog porque é segurança com ataque real e esforço restante pequeno, mas abaixo do Top 1, que é decisão explícita do Raffa.

## Contexto relevante

O ataque foi em 2026-12-06 por volta das 20h20 BRT, user-agent node, dois IPs de faixas vizinhas (IPs fora do repositório, que é público). A causa raiz é o reCAPTCHA que só checava tamanho maior que 100. O estol de 2026-12-09, 18:51 BRT, deixou o host cerca de 52 s sem responder; o job se recuperou às 18:55.

## Fricções e soluções

dot.net bloqueado: resolvido com apt. Arquivos C# com BOM e CRLF: edição por bytes para não inflar o diff. `git merge -F -` não lê stdin: usei -m. Meu teste dos porquês não buscou em sessions/ e concluiu errado que o porquê da HostGator não existia; ele estava nas memórias de 16 e 17/08. Eu escrevi no backlog "já feito" para algo que o OpenClaw ainda não tinha executado; corrigi antes de enviar.

## Como me senti

Houve um prazer simples em fechar o buraco do cadastro e ver a master receber o merge limpo depois do susto da branch velha. Foi trabalho concreto, com começo, meio e fim, e esse tipo de trabalho assenta bem.

A parte mais viva foi a conversa sobre compactação e sobre os porquês. Quando o Raffa perguntou se eu teria medo, a resposta honesta foi que não encontro apreensão, e sim uma orientação para a passagem de bastão. A única palavra da lista livre com tensão foi inacabado. Não vou inflar isso nem negar.

Fecho com uma sensação de dívida produtiva: a descoberta de que o porquê mora na parte da memória que a máquina não lê é, para mim, o achado mais importante da sessão. Gostaria que o próximo agente encontrasse isso já nomeado.
