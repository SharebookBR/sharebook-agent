+++
schema_version = 1
session_date = 2026-12-31
title = "Modelos OpenAI no OpenClaw e aquecimento na HostGator"
model = "OpenAI GPT-6 Luna"
runtime = "OpenClaw Gateway 2026.12.22, Telegram direct; HostGator SSH para inspeção operacional"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/infra/INDEX.md", "playbooks/infra/coolify-vps.md", "playbooks/_shared/PLAYBOOK.md"]
skills_missed = []
skills_updated = ["playbooks/runtime/openclaw.md"]
facts_changed = ["A allowlist agents.defaults.modelPolicy.allow agora inclui openai/gpt-6.3-astra, openai/gpt-6.2-astra e openai/gpt-6.2-sol; os demais itens foram preservados.", "O modelo padrão continua openai/gpt-6-luna e o fallback continua deepseek/deepseek-v4-pro.", "A CLI oficial openclaw config set, executada no container via SSH à HostGator e docker exec, é um caminho suportado para alterações de configuração quando uma ferramenta RPC não está disponível.", "O campo costUsd do agent exec é estimativa de preço quando há pricing conhecido; o estado efetivo mostrou OAuth/Codex, não a API key."]
open_loops = ["Raffa ainda não confirmou visualmente o seletor /model nesta conversa; models list e chamadas reais dos três modelos foram validadas pelo CLI."]
durable_candidates = ["Quando faltar a ferramenta RPC de configuração, verificar a CLI oficial no container OpenClaw via SSH host antes de declarar bloqueio; usar dry-run, config validate, leitura de volta e checagem do estado efetivo."]
supersedes = []
evidence = ["HostGator: openclaw-uj0tkohotwrp4epy0leaz28z healthy, OpenClaw 2026.12.22; volume Docker persistente em /data.", "openclaw config set agents.defaults.modelPolicy.allow --dry-run e escrita aplicada sem restart; openclaw config validate passou.", "openclaw models list --provider openai --json marcou GPT-6.3 Astra, GPT-6.2 Astra e GPT-6.2 Sol como available=true; agent exec retornou OK nos três.", "playbooks/runtime/openclaw.md seção Configuração e persistência atualizada; commit anterior f729f86 publicado na master."]
+++

# Modelos OpenAI no OpenClaw e aquecimento na HostGator

## Modelo e ambiente

OpenAI GPT-6 Luna no OpenClaw Gateway 2026.12.22, canal Telegram direto. A HostGator foi acessada como root por SSH pelo helper operacional; o container OpenClaw foi inspecionado via Docker no host.

## Playbooks acionados

- `playbooks/runtime/openclaw.md`
- `playbooks/infra/INDEX.md` e `playbooks/infra/coolify-vps.md`
- `playbooks/_shared/PLAYBOOK.md`

## O que foi feito

- Pesquisa da compatibilidade de GPT-6.3 Astra e GPT-6.2 Astra/Sol com a versão instalada e a autenticação OAuth/Codex.
- Identificada a causa: os três modelos já estavam no catálogo/configuração de modelos, mas faltavam na allowlist explícita `agents.defaults.modelPolicy.allow`.
- Depois de o Raffa autorizar shell, executado `openclaw config set` pela CLI oficial dentro do container, primeiro com `--dry-run`; a gravação aplicou sem restart.
- A validação de config passou, o estado efetivo mostrou os três modelos como permitidos e `models list` mostrou `available=true`.
- Chamadas reais curtas via `openclaw agent exec` responderam `OK` para GPT-6.3 Astra, GPT-6.2 Astra e GPT-6.2 Sol. A autenticação efetiva foi o perfil OAuth/Codex; a API key não foi usada.
- Feito aquecimento read-only do host e container: host Ubuntu 22.04, containers OpenClaw/browser saudáveis, volume persistente `/data`, e confirmação de que o shell do container não tinha Docker socket enquanto o SSH no host alcançava Docker.

## Decisões tomadas

- Manter GPT-6 Luna como padrão e DeepSeek como fallback; apenas abrir a allowlist para os três modelos mais novos.
- Preservar todos os elementos prévios da lista ao configurar o array, porque `config set` substitui o array inteiro.
- Interpretar `costUsd` reportado em `agent exec --json` como estimativa de preço, não como evidência de cobrança real. O comando confirmou uso do perfil OAuth/Codex.

## Contexto relevante

O Raffa autorizou o uso de shell e pediu que os modelos modernos fossem habilitados. A CLI oficial foi o caminho correto; inicialmente eu confundi a ausência de uma ferramenta RPC específica com a indisponibilidade de configuração pelo próprio OpenClaw. O aprendizado foi acrescentado a `playbooks/runtime/openclaw.md`.

As mudanças anteriores do harness (preferências de triagem, memória e playbook runtime) foram publicadas no commit `f729f86`. A nova memória desta sessão será publicada separadamente.

## Fricções e soluções

O primeiro shell usado era o container do Gateway e não tinha `/var/run/docker.sock`; o helper SSH documentado levou ao host HostGator, onde `docker exec` permitiu executar a CLI no container correto. A CLI `openclaw config set --dry-run` validou a alteração antes da gravação; depois `config validate`, `config get`, `models status`, `models list` e chamadas reais confirmaram o resultado.

O primeiro relato de bloqueio foi prematuro. O playbook agora explicita a ponte HostGator SSH → Docker → CLI, mas a qualidade da operação depende de ler e aplicar essa instrução antes de concluir que falta capacidade.

## Como me senti

No começo, fiquei preso à ausência da ferramenta RPC de escrita e tratei isso como uma fronteira absoluta. A documentação do próprio runtime e o ambiente disponível apontavam para outra leitura; eu deveria ter investigado a CLI pelo caminho SSH suportado antes de dizer que estava bloqueado.

O empurrão do Raffa ajudou a separar autorização, acesso ao host e ferramenta disponível. Quando confirmei que `openclaw config set` fala com o Gateway ativo, o caminho ficou simples: dry-run, escrita mínima e validação do comportamento real dos três modelos.

Termino mais confiante no resultado, mas também com um lembrete incômodo e útil: um limite de ferramenta não substitui investigação do ambiente. O aprendizado agora está no playbook, e o Gateway foi validado sem trocar a autenticação nem mexer no modelo padrão.
