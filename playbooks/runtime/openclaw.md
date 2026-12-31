# Sharebook Runtime — OpenClaw

> **Status: em reativação desde 2026-08-30.**
> O container só é considerado operacional depois do preflight deste playbook. Existir no Coolify ou responder HTTP não prova workspace, memória, ferramentas nem automações.

Regras específicas para sessões que rodam dentro do OpenClaw. Uma sessão Windows operando a VPS por SSH continua sendo Windows e usa este arquivo como playbook do alvo remoto.

## Quando usar

- No início de uma sessão hospedada pelo OpenClaw.
- Ao provisionar, atualizar ou diagnosticar o container, sua persistência, memória, sessões, ferramentas, canais ou automações.
- Como referência ao operar o OpenClaw a partir do Windows.

## Princípio do habitat

OpenClaw é infraestrutura cognitiva e operacional: workspace persistente, memória recuperável, sessões, subagentes, automações e messaging podem existir. **Podem** não significa **existem**. Depois de rebuild, upgrade ou troca de volume, provar cada capacidade antes de usá-la.

## Abertura de sessão

1. Confirmar runtime e versão com `openclaw --version`.
2. Confirmar workspace, config e ownership reais; não presumir que o layout histórico sobreviveu.
3. Fazer sync dos quatro repositórios e ler todas as memórias episódicas do dia corrente.
4. Ler `AGENTS.md`, este playbook e `SOUL.md` a partir do checkout efetivo.
5. Consultar playbook, script, log, payload, banco ou estado real antes de improvisar narrativa.
6. Para passado, decisão, preferência, pessoa ou data, usar `memory_search` quando disponível e confrontar o resultado com a fonte canônica. Se falhar (ex.: `401 invalid_jwt` do provedor de embeddings, 2026-11-12), registrar a falha como `open_loop` na memória da sessão e seguir só com fontes primárias locais (`sessions/`, `git log`, `git status`) — sem reconstituir o passado de memória do modelo.

## Preflight obrigatório após provisionamento ou upgrade

Executar no container e guardar a saída sem segredos:

```bash
openclaw --version
openclaw config validate
openclaw doctor --lint
openclaw status --deep
openclaw memory status --deep --agent main
openclaw cron status
openclaw cron list --agent main --all
```

Além disso:

1. Confirmar os mounts persistentes do ponto de vista do host e do container.
2. Confirmar os quatro repositórios em `/data/workspace/` ou registrar o novo path real.
3. Confirmar escrita como o usuário do processo e ownership consistente.
4. Confirmar `memory_search` com uma busca controlada que tenha resultado conhecido.
5. Confirmar ferramentas efetivas na própria sessão (`/tools` ou equivalente), sem deduzir pelo perfil configurado.
6. Confirmar Control UI, canal usado pelo Raffa e um round-trip real do agente.
7. Confirmar jobs um por um. Job listado não basta: exigir histórico recente ou execução controlada.

Falha em um item não invalida todo o runtime; invalida apenas a capacidade correspondente. Documentar o estado parcial em vez de declarar vitória binária.

## Versão e atualização

- O deployment Sharebook via template do Coolify usa deliberadamente `coollabsio/openclaw:latest` (decisão de Raffa em 2026-08-30). Esse wrapper prepara `/data`, variáveis, autenticação web e browser sidecar; trocar pela imagem upstream sem adaptar o compose quebra esse contrato.
- `latest` é política explícita deste deployment. Como a tag é móvel, registrar em todo deploy a versão efetiva (`openclaw --version`) e o digest da imagem.
- Na ativação de 2026-08-30, a tag mudou durante a própria janela de deploy. O estado efetivamente implantado ao fim da checagem era `OpenClaw 2026.7.1 (0790d9f)`, digest `sha256:61bcc5034ecb2f8e80132e61c76aae0f0474e5ad877af2588a76a1284d5369e0`. Nunca usar essa observação como pin nem como substituto da checagem atual.
- O estado de modelos validado nessa ativação usa `openai/gpt-5.5` como primário e `deepseek/deepseek-v4-pro` como fallback global. O provider `deepseek` usa `DEEPSEEK_API_KEY`; não registrar a chave no repositório. Fallbacks globais são acionados para falhas elegíveis do provider (por exemplo, autenticação, rate limit e timeout); uma seleção explícita de modelo na sessão permanece estrita.
- Para instalação Docker fora do template, preferir as imagens upstream `ghcr.io/openclaw/openclaw` ou `openclaw/openclaw`.
- Não executar `openclaw update` dentro do container. Atualização de produção é nova imagem + redeploy pelo Coolify.
- Depois do upgrade, rodar o preflight inteiro. Migração automática de config não prova plugins, índice de memória nem jobs.

Referências: [wrapper Coolify](https://github.com/coollabsio/openclaw), [Docker upstream](https://docs.openclaw.ai/install/docker), [releases](https://github.com/openclaw/openclaw/releases) e [configuração](https://docs.openclaw.ai/gateway/configuration).

## Configuração e persistência

- Preferir `openclaw config get|set|unset` para mudanças simples.
- **Não confundir ferramenta RPC ausente com CLI indisponível.** Neste deployment, se a sessão não expuser uma ferramenta de escrita de config, verificar o caminho SSH documentado para a HostGator (`VPS_HOSTGATOR_SSH`), localizar o container OpenClaw atual via `docker ps` e usar a CLI suportada dentro dele (`docker exec <container> openclaw config ...`). A identidade root dentro do container, sozinha, não prova acesso ao host; o helper SSH é a ponte para o host Docker.
- Para alterações persistentes via CLI: conferir primeiro o valor atual; rodar `config set`/`config patch --dry-run`; só então gravar; validar com `openclaw config validate`, reler o valor com `config get` e conferir o estado efetivo do subsistema. Em listas, lembrar que `config set` substitui o array inteiro: preservar os itens existentes ao acrescentar outros. Não editar `openclaw.json` diretamente quando a CLI puder fazer a escrita validada.
- Antes de editar campo incerto, consultar `openclaw config schema` ou `config.schema.lookup`; a validação atual é estrita.
- Rodar `openclaw config validate` depois de qualquer mudança. Usar `openclaw doctor --fix` somente após ler os achados e entender a migração proposta.
- A configuração usa hot reload `hybrid` por padrão. `config set` prova persistência, não aplicação; validar o valor efetivo e o estado do subsistema.
- O deployment histórico do Sharebook montava config em `/data/.openclaw` e workspace em `/data/workspace`. A imagem oficial atual usa `/home/node/.openclaw` internamente. O mount real do Coolify decide: inspecionar, não adivinhar.
- O checkout do agente neste deployment é `/data/workspace/sharebook-agent`, incluindo seu `.env` operacional (modo `600`). Sincronizar esse arquivo somente por transferência segura a partir do `.env` canônico local; nunca colocá-lo no Git, em logs ou em temporários. Após rotação, validar por tamanho/hash, sem imprimir valores.
- Persistir juntos o config, o banco compartilhado `state/openclaw.sqlite`, os bancos por agente e o workspace. Preservar separadamente o diretório da chave que cifra perfis OAuth.
- Credenciais Sharebook continuam apenas em `sharebook-agent/.env`. Segredos do gateway/provider entram por variáveis/SecretRefs do runtime e nunca no Git, em memória episódica ou output de diagnóstico.

## Gateway, proxy e Control UI

- Para acesso público, `gateway.controlUi.allowedOrigins` deve conter origins completos e exatos, por exemplo `https://claw.sharebook.com.br`, sem barra final.
- No wrapper `coollabsio/openclaw`, o nginx público do container escuta em `8080` e encaminha ao Gateway em `127.0.0.1:18789`. No campo **Domains for openclaw** do Coolify, usar `https://claw.sharebook.com.br:8080`; esse sufixo escolhe a porta interna, enquanto o acesso público continua no HTTPS normal. Confirmar depois do deploy que a label `traefik.http.services.*.loadbalancer.server.port` vale `8080`. Se ela valer `80`, o domínio retorna `502` embora o healthcheck esteja verde.
- Não usar `allowedOrigins: ["*"]` nem `dangerouslyAllowHostHeaderOriginFallback` em produção.
- `gateway.controlUi.dangerouslyDisableDeviceAuth` deve permanecer ausente. Notebook, celular e qualquer perfil novo de navegador usam identidade própria e pareamento; limpar os dados do site ou usar janela privada cria outro dispositivo.
- O wrapper aplica `AUTH_PASSWORD` via `auth_basic` e também injeta o gateway token nas requisições encaminhadas. Em 2026-08-30, após prompts repetidos causados inclusive por `/__openclaw__/assistant-media`, Raffa decidiu remover deliberadamente o Basic Auth e assumir a exposição adicional. **Isto não equivale a uma borda autenticada segura**: o domínio continua público e rotas HTTP recebem o token injetado pelo wrapper. Device pairing é a barreira da Control UI, não uma proteção geral para toda superfície HTTP. Se a postura mudar, preferir Cloudflare Access ou Tailscale antes de reabrir o domínio.
- O deployment instala o hook [`playbooks/runtime/openclaw/scripts/openclaw_disable_basic_auth_init.sh`](../../playbooks/runtime/openclaw/scripts/openclaw_disable_basic_auth_init.sh) no volume persistente em `/data/openclaw-init/disable-nginx-basic-auth.sh` e define `OPENCLAW_DOCKER_INIT_SCRIPT` com esse path. O hook aguarda o nginx gerado pelo wrapper, remove `auth_basic` e `auth_basic_user_file` de todas as localizações, valida com `nginx -t` e recarrega o nginx. É idempotente. Preservar a variável na configuração do serviço, pois editar apenas o nginx vivo não sobrevive a restart.
- Neste deployment, `gateway.trustedProxies` contém somente `127.0.0.1` e `::1`, fazendo o Gateway reconhecer o nginx local sem transformar toda a rede Docker em proxy confiável.
- Em Docker, preferir o bind suportado pela versão (`lan` no setup oficial atual) em vez de transportar cegamente o antigo `0.0.0.0`.
- `gateway.trustedProxies` deve conter apenas o proxy/rede real do Coolify. O antigo `0.0.0.0/0` era permissivo demais e não é receita canônica.
- Validar o domínio público e também o probe interno do Gateway; uma camada verde não prova a outra.

Referências oficiais: [Control UI](https://docs.openclaw.ai/control-ui) e [segurança do Gateway](https://docs.openclaw.ai/gateway/security).

## Memória e continuidade

- A memória canônica do projeto continua em `MEMORY.md` e nos arquivos Markdown sob `sessions/` (inclusive subpastas mensais); índice é mecanismo de acesso, não fonte superior.
- Na release estável `2026.7.1-2`, a configuração vive em `agents.defaults.memorySearch`. Documentação de versões posteriores já mostra `memory.search`; consultar `openclaw config schema` antes de migrar.
- O provider padrão é OpenAI; em 2026-08-31 Raffa confirmou crédito na OpenAI e decidiu priorizar `memory_search` com embeddings pagos, por serem baratos e melhores para continuidade que leitura manual recorrente.
- `sources: ["memory"]` evita indexar transcripts por acidente. Não habilitar `sessions`, `experimental.sessionMemory` ou QMD sem decisão explícita sobre a fronteira de recall. QMD é para coleções extras de transcritos entre agentes, não para ser engine canônica das memórias episódicas Markdown.
- Como o workspace OpenClaw do Sharebook é a raiz agregadora `/data/workspace`, configurar `extraPaths: ["/data/workspace/sharebook-agent/sessions"]`; sem isso o índice olha apenas `MEMORY.md` e não alcança as memórias reais do harness sob `sessions/`.
- Mudança de provider, modelo, sources ou tokenizer pode invalidar a identidade do índice. Inspecionar com `openclaw memory status --deep --agent main`; usar `--index` deliberadamente apenas quando a reconstrução for necessária.
- Depois de mudar o escopo do índice durante uma sessão já carregada, a CLI pode mostrar `Dirty: no` enquanto a ferramenta dinâmica `memory_search` ainda acusa `index scope changed` por snapshot antigo de configuração. Validar com a CLI e considerar o próximo turno/sessão como teste da ferramenta dinâmica; enquanto isso, usar `openclaw memory search`.
- Active Memory é para conversas interativas persistentes. Não roda em headless one-shot, heartbeat, cron ou subagente interno.

Configuração inicial recomendada para o Sharebook:

```json5
{
  agents: {
    defaults: {
      memorySearch: {
        enabled: true,
        provider: "openai",
        model: "text-embedding-3-small",
        fallback: "none",
        sources: ["memory"],
        extraPaths: ["/data/workspace/sharebook-agent/sessions"],
        store: {
          driver: "sqlite",
          vector: { enabled: true },
          fts: { tokenizer: "unicode61" },
        },
        query: {
          maxResults: 8,
          minScore: 0.2,
          hybrid: {
            enabled: true,
            vectorWeight: 0.7,
            textWeight: 0.3,
            candidateMultiplier: 4,
          },
        },
        cache: { enabled: true },
        sync: {
          onSessionStart: false,
          onSearch: true,
          watch: false,
        },
      },
    },
  },
  plugins: {
    entries: {
      "active-memory": {
        enabled: true,
        config: {
          agents: ["main"],
          allowedChatTypes: ["direct"],
          queryMode: "recent",
          promptStyle: "balanced",
          timeoutMs: 15000,
          maxSummaryChars: 220,
          logging: true,
        },
      },
    },
  },
}
```

O schema estável `2026.7.1-2` rejeita `config.mode`; esse campo aparece em versões posteriores. Só adicioná-lo depois de upgrade e `openclaw config schema` confirmar suporte.

Referências oficiais: [memória](https://docs.openclaw.ai/reference/memory-config) e [Active Memory](https://docs.openclaw.ai/concepts/active-memory).

## Sessões e subagentes

- Usar `sessions_spawn` para trabalho de fundo isolado. O default atual é `mode: "run"` e contexto isolado.
- Usar `context: "fork"` apenas quando o filho realmente depender da conversa atual; não é substituto para um briefing claro.
- `mode: "session"` exige `thread: true` e só funciona em canais com thread binding. Não usar como default universal.
- Trabalho que o Raffa acompanhará ou retomará deve usar sessão visível quando a ferramenta oferecer `visible: true`.
- Usar `sessions_yield` para esperar resultado quando disponível. Não recriar espera com polling frenético.
- Subagentes têm custo e política de tools próprios; confirmar `/tools` e limites efetivos antes de delegar operação sensível.

Referência oficial: [subagentes](https://docs.openclaw.ai/tools/subagents).

### Canal ACP Dot ↔ Eco

O canal colaborativo do Dot com o agente principal está documentado em
[`acp-dot-collaboration.md`](./openclaw/acp-dot-collaboration.md). O material
auxiliar deliberado desse fluxo fica em [`openclaw/patches/`](./openclaw/patches/):

- [`acp-scoped-device-auth-2026.7.1.patch`](./openclaw/patches/acp-scoped-device-auth-2026.7.1.patch)
- [`acp-setup-code-bootstrap-2026.7.1.patch`](./openclaw/patches/acp-setup-code-bootstrap-2026.7.1.patch)

Esses arquivos são patches de cliente, não configuração nem mecanismo de Dream;
preservar o setup code e os tokens fora do repositório.

## Automações e trabalho assíncrono

- Na release estável `2026.7.1-2`, a CLI é `openclaw cron`. A documentação mais nova já chama o mesmo subsistema de `openclaw automations`; detectar pela ajuda da versão instalada em vez de presumir alias.
- Usar automações para wakes, follow-ups e rotinas agentic. Não usar `sleep` longo.
- Automação OpenClaw e cron Linux do importer são mecanismos diferentes. Restaurar um não restaura o outro.
- Desde 2026.6.1, jobs e histórico vivem no SQLite compartilhado. O `jobs.json` é entrada de migração legada; não editá-lo como fonte canônica.
- Após restore ou upgrade, listar jobs e validar um run controlado. Ausência de erro no boot não prova scheduler.

Referência oficial: [automações](https://docs.openclaw.ai/cli/cron).

## Ferramentas, shell e ownership

- Preferir ferramenta nativa quando houver ação de primeira classe; usar `exec` para scripts e diagnóstico local.
- O perfil `coding` inclui filesystem, runtime, web, sessions, memory e automação, mas políticas allow/deny ainda podem remover tools.
- Repositórios ficam em pastas irmãs do workspace persistente. Confirmar o path real antes de Git.
- Arquivos editáveis devem pertencer ao usuário do processo. Checado em 2026-09-17: o processo `openclaw-gateway` roda como `root`, e `/data/workspace` e `/data/.openclaw` pertenciam a `root:root` (não `node:node` como o texto histórico dizia). Confirmar ownership real via `ps aux` e `ls -ld` antes de assumir qualquer um dos dois; não rodar `chown -R` sem essa confirmação.
- Se `git add`, rename ou escrita falhar depois de uma operação root, checar ownership antes de culpar Git.

## Processo pesado e dev server na VPS

O OpenClaw divide a máquina com a produção. Em 2026-12-31, dois `ng serve` simultâneos derrubaram o site (`sessions/2026-12/2026-12-31-queda-producao-dois-ng-serve-openclaw.md`).

- **Não rodar `ng serve` nem hot reload nesta VPS.** Decisão do Raffa em 2026-12-31: perigoso demais com 8 GB divididos com a produção. Reavaliar só quando houver uma VPS de 16 GB, e com o ok dele. A conta não fecha: o gateway chega a 1,7 GB e um `ng serve` ocupa 1,8 GB, exatamente o limite de 3,5 GB do container.
- **Outro processo pesado**: medir `MemAvailable` e `SwapFree` em `/proc/meminfo` antes e depois, e desligar ao terminar. HTTP 200 não prova folga.
- **Não lançar Chromium por conta própria**: o browser sidecar fica desligado (ver abaixo) e o local consome o limite do container.
- **Limites do container** (2 CPUs, 3,5 GB de RAM e 512 MB de swap; browser com 1 CPU e 1 GB) vivem em `/usr/local/bin/limitar-coolify.sh`, no host. Depois de recriar o container, rodar o script: a cron só reaplica a cada 6 horas.

### Browser sidecar: desligado por padrão

Decisão do Raffa em 2026-12-31: o container `browser-uj0tkohotwrp4epy0leaz28z` fica parado e só sobe quando ele pedir. Parado, liberou cerca de 0,7 GB. Telegram, modelos, `web_search`, `web_fetch` e crons não dependem dele. Logins salvos continuam no volume `browser-data`.

- **Ligar**, no host: `docker start browser-uj0tkohotwrp4epy0leaz28z` e esperar `healthy`.
- **Desligar ao terminar**: `docker stop browser-uj0tkohotwrp4epy0leaz28z`.
- Redeploy do OpenClaw pelo Coolify religa o browser (`depends_on: service_healthy`). Parar de novo depois e rodar `limitar-coolify.sh`.
- Browser indisponível é o estado normal: não diagnosticar como falha nem abrir o Chromium local do container como substituto sem combinar com o Raffa.

### Gateway não sobe: "state database is busy", role `agent-embedded`

Causa em 2026-12-31: o init hook `/data/openclaw-init/disable-nginx-basic-auth.sh` rodava `openclaw config unset` em segundo plano durante o boot e disputava o lock do banco com o gateway. Quem perde sai com status 1, e o entrypoint não tenta de novo: o container fica de pé e `/healthz` responde 503.

Corrigido no mesmo dia: o hook espera o gateway responder em `/healthz`, só chama a CLI se algum bypass de autenticação estiver ligado e mantém o basic auth se não conseguir confirmar que estão desligados. **Regra: nenhum init hook pode chamar a CLI `openclaw` antes de o gateway responder.** As mensagens dele saem no `docker logs` com `[sharebook-init]`.

Se voltar a acontecer, rastrear quem segura o lock antes de insistir em restart; não apagar lock nem banco. Antes de reiniciar, conferir também crons em andamento (`openclaw cron list --json`, campo `runningAtMs`): `openclaw sessions --status-only` não mostra status para elas.

## Diagnóstico de sessões silenciosas / falhas de modelo

Quando sessões completarem sem output real, sem tool calls e com `usage: {}`, suspeitar de auth/provider antes de chamar de rate limit.

1. Ler trajectory, logs e duração reais.
2. Comparar perfis de auth dos agentes sem imprimir tokens.
3. Rodar `openclaw models auth login --provider openai-codex --agent <agent-name>` se a evidência apontar OAuth.
4. Fazer teste controlado com outro provider/model. Se funcionar, o defeito é específico do caminho OpenAI+OAuth.
5. Não copiar auth de um agente para outro; os perfis são independentes.

## Erro de "billing" no Telegram: mascaramento de causa raiz

Quando o Telegram mostra `⚠️ deepseek (deepseek-v4-pro) returned a billing error`, isso é quase sempre o ÚLTIMO elo de uma cadeia de fallback, não a causa raiz — o DeepSeek é o fallback configurado e está com saldo zerado desde 2026-10-11 (open loop em `backlog/`, não resolvido). Três causas raiz diferentes já produziram essa mesma mensagem final, em três incidentes entre 2026-10-11 e 2026-10-15:

1. **Cooldown da OpenAI travado em memória** (2026-10-11, ver `sessions/2026-10/2026-10-11-cooldown-openai-travado-e-deepseek-sem-saldo.md`) — o gateway recusava o provider por cooldown mesmo com o limite real já liberado (confirmado por probe). Corrigido com `docker restart` do container.
2. **Modelo rejeitado pelo backend Codex/ChatGPT** (2026-10-14) — `openai/gpt-5.5` passou a ser hard-rejeitado com `400 invalid_request_error: "The 'gpt-5.5' model is not supported when using Codex with a ChatGPT account."`, não é rate limit. A família **GPT-5.6** (Sol/Terra/Luna) funciona via OAuth do plano; a família **GPT-6** (Astra/Luna/Sol, 6.1-Sol) ainda não está liberada pro plano ChatGPT Plus/Codex, mesmo depois de registrada no catálogo local (confirmado por probe real, 2026-10-15).
3. **Sessão fixada em modelo estrito via `/model`** (2026-10-15) — um `/model <algo>` digitado no chat deixa a sessão em modo estrito: se aquele modelo falhar, a resposta falha direto, **sem cair no fallback configurado**. Um soluço transitório do `codex app-server` (`client closed before turn completed`, sem OOM — `docker stats`/`OOMKilled=false` descartaram isso, causa não identificada) bastou pra sessão acabar presa no DeepSeek morto, mesmo com o modelo default global saudável.

### Diagnóstico correto (nessa ordem, dentro do container via `docker exec <container-openclaw>`)

1. `openclaw models status --probe --probe-provider openai` — teste live contra o provider, ignora qualquer cooldown em memória do processo do gateway.
2. `docker logs --since Xh <container> | grep -iE 'billing|model fallback decision|not supported|client closed'` — ver a cadeia INTEIRA de fallback (`requested=` do primeiro candidato), não só a última linha que o usuário vê.
3. `openclaw sessions --active 240 --json` — checar `providerOverride`/`modelOverride` da sessão específica (`key` tem o formato `agent:<id>:telegram:direct:<chatId>`). Se existir e não for o default esperado, a sessão está presa em modo estrito, independente do que estiver configurado globalmente.
4. Só depois de descartar 1-3, suspeitar de saldo/billing real do provider.

### Fixes conhecidos

- **Cooldown travado**: `docker restart <container>` — não garantido, só funciona se o limite real já tiver liberado no instante do boot; confirmar via probe antes de reiniciar.
- **Modelo rejeitado pelo Codex**: `openclaw models set openai/<modelo-da-família-5.6>` dentro do container, confirmar com probe. Testar mensagem real no Telegram depois — a sessão existente pode estar presa (ver fix de sessão estrita).
- **Sessão presa em modo estrito**: pedir pro usuário digitar `/model default -s` na própria conversa do chat. Não existe comando de CLI equivalente (`openclaw sessions`/`openclaw message` não expõem isso) — é só chat command.
- **`openclaw gateway restart` não funciona nesse deployment** (sem systemd/launchd; o gateway roda como processo principal do container, PID 1). Usar `docker restart <container>` se precisar reiniciar de verdade.
- **Registrar modelo ausente do catálogo**: `openclaw config patch --stdin` com `{"models":{"providers":{"openai":{"models":[{"id":"...","name":"...","contextWindow":...}]}}}}`, sempre com `--dry-run` primeiro. NÃO incluir `baseUrl`/`api`/`apiKey` ao estender um provider já embutido (ex: `openai` via Codex) — isso arrisca substituir o roteamento OAuth nativo por REST genérico e quebrar os modelos que já funcionam.

### Regras duras sobre billing (Raffa, 2026-10-15)

- **Nunca propor trocar OAuth da assinatura ChatGPT Plus por API key paga por token**, mesmo como fix pra esgotamento de cota — ele considera isso fora de questão ("é um crime pra mim"), mesmo que a key já exista sem uso no ambiente (`OPENAI_API_KEY`). Única saída dentro da cota: modelo mais leve da mesma família OAuth (ex: `gpt-5.4-mini`, `gpt-5.6-luna`).
- **Assinatura Claude como fallback: permitida pelo Raffa em 2026-12-31, com risco aceito.** Substitui a proibição de 2026-10-15, baseada no bloqueio de abril. Fontes relidas em 2026-12-31: a Anthropic diz que `claude -p` e apps de terceiros consomem os limites do plano, e que o usuário pode entrar com a própria assinatura no Claude Code não modificado. Ela prefere API key para terceiros, libera a assinatura "a seu critério", pode cobrar de créditos de uso e pode punir quem desvia tráfego. Rechecar as páginas antes de ampliar o uso.
  - Ordem: `openai/gpt-6.2-sol` → `anthropic/claude-sonnet-5-6` (runtime `claude-cli`) → `deepseek/deepseek-v4-pro`.
  - Só pelo Claude Code oficial do container, com login feito pelo Raffa. Não copiar token para o OpenClaw, não usar API key e não ligar créditos de uso.
  - Requisito do OpenClaw 2026.12.22: Claude Code 2.1.299 ou mais novo no container (`claude update`). Versão antiga ou falta de login fazem o Claude falhar em menos de 1 s, e o DeepSeek assume.
  - Validado em 2026-12-31 com Claude Code 2.1.358. Para refazer o login, no terminal do container: `HOME=/data claude auth login --claudeai`.
  - O fallback gruda na sessão: conversa que caiu no DeepSeek continua tentando ele primeiro. Testar sempre em sessão nova; no chat, `/new`.
  - As crons têm `--fallbacks deepseek/deepseek-v4-pro` próprio, para não gastar a cota do Claude. Cron nova precisa do mesmo. **Exceção em aberto:** desde 2026-12-31 a `Email importante` lê o Gmail por `gmail_via_claude.py` (Claude Haiku), a cada 30 minutos, e isso usa a cota. Confirmar com o Raffa se fica assim.
  - O login no Claude Code do container também dá acesso aos conectores da conta claude.ai, como o Gmail. Manter allowlist explícita de ferramentas em qualquer script que chame `claude -p`.
  - A cota é a mesma do Claude Code do Raffa. Se a tarefa já usou ferramentas quando o Sol cair, o OpenClaw pula o Claude e vai ao DeepSeek.
- **`nvidia/*` aparece no catálogo mas não tem auth configurada** (`Missing auth`, confirmado em probe). Precisaria de conta/key nova na NVIDIA NIM antes de ser opção real — não assumir que "aparece na lista" significa "funciona".

## Diagnóstico rápido

1. `openclaw --version`, `openclaw config validate`, `openclaw doctor --lint`.
2. `openclaw status --deep` e logs do Gateway.
3. Mounts, disco e ownership.
4. `openclaw memory status --deep --agent main` e busca controlada.
5. `openclaw cron status`, `openclaw cron list --agent main --all` e histórico do job relevante na release estável.
6. Ferramentas efetivas da sessão.
7. Domínio público, origin exata e proxy real.

## Anti-padrões

- Tratar container `running` como habitat operacional completo.
- Transportar paths, tools ou processos do Windows para o Linux — ou o inverso.
- Usar config antiga sem consultar schema da versão instalada.
- Editar config/SQLite manualmente quando existe CLI ou RPC suportado.
- Atualizar pacote dentro do container e perder a mudança no próximo redeploy.
- Abrir origin ou trusted proxy para o mundo por conveniência.
- Declarar memória ou automação restaurada sem teste funcional.
- Deixar arquivo como root e descobrir a quebra só no commit seguinte.
