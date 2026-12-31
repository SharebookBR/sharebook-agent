# Coolify VPS Playbook

## Objetivo
- Guiar exploração operacional do VPS com Coolify sem depender de memória improvisada.
- Centralizar o passo a passo para diagnóstico de lentidão, saúde de containers e revisão de limites.

## Regra de Segredos
- Nunca registrar senhas, tokens, chaves, webhooks ou qualquer outro dado sensível neste arquivo.
- Credenciais devem ser lidas apenas do `.env`.
- Ao documentar comandos, referenciar apenas "ler do `.env`" sem repetir valores.
- No caso do VPS, o `.env` deve usar variáveis reais como `VPS_SSH_HOST`, `VPS_SSH_PORT`, `VPS_SSH_USER` e `VPS_SSH_PASSWORD`.
- Não usar `rg`, `grep` ou `cat` bruto no `.env` para descobrir variáveis: isso imprime valores no output da sessão. Para inventário seguro, listar somente as chaves, por exemplo `python -c "from pathlib import Path; print('\\n'.join(line.split('=', 1)[0] for line in Path('.env').read_text().splitlines() if '=' in line and not line.lstrip().startswith('#')))"`.
- Se um segredo aparecer em output de ferramenta, tratar como vazamento operacional: não repetir o valor, registrar a fricção sem o segredo e abrir pendência de rotação.

## Primeira Leitura
- Ler o `.env` para obter `VPS_SSH_HOST`, `VPS_SSH_PORT`, `VPS_SSH_USER` e `VPS_SSH_PASSWORD`.
- Assumir que o acesso é somente leitura até existir alinhamento explícito para alterar algo.
- Antes de mexer em tuning, coletar evidências.

## Estratégia de Acesso
- Este playbook assume sessões futuras em Windows com PowerShell.
- No Windows/PowerShell, `ssh` nativo pode existir sem helper para senha (`sshpass`, `plink`, módulos SSH do PowerShell).
- Se o acesso for por senha e não houver helper disponível, usar `python` com `paramiko`.
- O caminho preferido neste projeto é usar `playbooks/_shared/scripts/infra/vps_ssh.py` em vez de reescrever bloco inline.
- Antes de improvisar, verificar o que existe no ambiente: `ssh`, `plink`, `sshpass`, módulo `Posh-SSH` e pacote `paramiko`.
- Se `paramiko` não estiver instalado, instalar localmente no usuário e seguir por script curto.
- Evitar gambiarras interativas frágeis para injetar senha no `ssh`.

 - Confirmar cedo se `paramiko` já está instalado com `python -c "import paramiko; print(paramiko.__version__)"`.

## Qual VPS é a produção

Desde **17/08/2026** a produção roda na **HostGator**: host, porta e credenciais no `.env` sob o prefixo `VPS_HOSTGATOR_SSH_*`.

A VPS antiga da Hostinger foi desprovisionada (confirmado pelo Raffa em 08/09/2026). **Não usar `VPS_SSH_*` como produção** — esse prefixo é legado.

## Script Base para Windows
- Script reutilizável: `playbooks/_shared/scripts/infra/vps_ssh.py`
- `--prefix` escolhe o conjunto de credenciais no `.env`. Padrão: `VPS_SSH` (caixa antiga).
- Exemplo de uso:

```powershell
# produção (HostGator)
python .\scripts\infra\vps_ssh.py --prefix VPS_HOSTGATOR_SSH --cmd "uptime"
python .\scripts\infra\vps_ssh.py --prefix VPS_HOSTGATOR_SSH --cmd "docker ps"

# caixa antiga (Hostinger), enquanto existir
python .\scripts\infra\vps_ssh.py --cmd "uptime"
```

- Para rodar vários comandos na mesma conexão:

```powershell
python .\scripts\infra\vps_ssh.py `
  --cmd "uptime" `
  --cmd "df -h" `
  --cmd "docker ps --format 'table {{.Names}}\t{{.Status}}'"
```

- O script lê o `.env` da raiz por padrão.
- O script espera as variáveis `VPS_SSH_HOST`, `VPS_SSH_PORT`, `VPS_SSH_USER` e `VPS_SSH_PASSWORD`.
- Script local deste pacote: `playbooks/infra/coolify-vps/scripts/check_sqs_duplicates.py`, usado para diagnosticar duplicidade na fila SQS quando o incidente pedir essa evidência.
- Para consultas maiores ou com SQL, preferir `--script-file` com arquivo temporário no `codex-temp/` da raiz agregadora do workspace (`/data/workspace/codex-temp/` no OpenClaw, `C:\Repos\SHAREBOOK\codex-temp\` no Windows), em vez de insistir em quoting inline no PowerShell.
- `--script-file` do `vps_ssh.py` não executa um shell script multilinha; ele lê um comando remoto por linha. Heredoc, blocos SQL multilinha e scripts com várias linhas soltas vão quebrar feio.
- Para `psql` via `docker exec ... sh -lc`, preferir `sh -lc "psql ... -c \"SQL...\""` com aspas duplas por fora e SQL em uma linha. Esse padrão sobrevive melhor quando a query tem `interval`, datas, `timezone(...)` e identificadores com aspas.
- Limpar os arquivos temporários em `codex-temp/` ao final da investigação. Não criar `sharebook-agent/codex-temp/`; o harness não é depósito de scratch.
- `vps_ssh.py` já reconfigura `stdout`/`stderr` para UTF-8 com `errors="replace"` (fix 2026-07-15) — saída remota com emoji/acentuação não deve mais estourar `UnicodeEncodeError` no console CP1252 do Windows. Se aparecer mesmo assim, o script está desatualizado localmente (sync com o repo).

## Reconhecimento do ambiente Sharebook
- Confirmar cedo os containers com `docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}'`.
- Não presumir que o banco da aplicação é o `coolify-db`; no ambiente atual ele é o Postgres do próprio Coolify.
- **Achar o Postgres da aplicação pela IMAGE, não pelo nome.** O Coolify gera nomes aleatórios (hoje `fgsgwsckccgk8sccc4gg0gg0`), então qualquer `grep postgres | head -1` acerta o `coolify-db` e devolve "role does not exist" — erro que parece de credencial e é de container errado:
  ```
  docker ps --filter ancestor=postgres:17-alpine --format '{{.Names}}'
  ```
  O Coolify roda `postgres:15-alpine`; a aplicação, `postgres:17-alpine`.
- Descobrir o banco real da aplicação inspecionando as envs do `sharebook-api`, principalmente `DatabaseProvider` e `ConnectionStrings__PostgresConnection`.
- O `ConnectionStrings__DefaultConnection` pode continuar apontando para SQL Server legado. Não assumir que ele ainda é o banco ativo só porque está preenchido.

## Reconhecimento Inicial
- Identificar sistema operacional, uptime, disco e memória.
- Listar containers Docker ativos.
- Ler `crontab -l`.
- Verificar scripts operacionais customizados em `/usr/local/bin/`.

## Deploy manual quando o webhook não enfileira

Se o push chegou ao GitHub mas não apareceu em `application_deployment_queues`, enfileirar pelo helper interno do próprio Coolify. Usar sempre o SHA completo de 40 caracteres retornado por `git rev-parse HEAD`:

```bash
docker exec coolify php artisan tinker --execute='$app=\App\Models\Application::where("name","NOME-DA-APP")->firstOrFail(); $result=queue_application_deployment(application:$app,deployment_uuid:new_public_id(),commit:"SHA-COMPLETO-DE-40-CARACTERES"); echo json_encode($result);'
```

Não usar SHA curto. O Coolify aceita o valor na fila, mas depois executa `git fetch --depth=1 origin <sha>`; o GitHub não resolve o SHA abreviado como ref remota e o deploy falha com `fatal: couldn't find remote ref` antes do build.

Validar em três camadas:

1. `application_deployment_queues`: `status = finished` para o UUID retornado;
2. `docker ps`: imagem com o SHA completo esperado e container `healthy`;
3. estado funcional real: endpoint ou página servindo o contrato novo. Imagem correta sem prova funcional ainda não encerra a publicação.

Enfileirar backend e frontend em sequência quando ambos mudarem, para não disputar CPU de build no mesmo servidor.

## Variáveis de ambiente de aplicações

Valores em `environment_variables.value` no banco do Coolify são criptografados pelo model Laravel do Coolify. Não fazer `insert`/`update` cru nessa tabela para configurar env vars de aplicação: o deploy tenta descriptografar, falha com `DecryptException` e pode abortar antes de gerar o container novo.

Preferir UI/API do Coolify. Se precisar automatizar pelo VPS, executar código Laravel dentro do container `coolify` usando o model `App\Models\EnvironmentVariable`, de modo que o mutator de criptografia grave o valor corretamente. Validar depois no container da aplicação imprimindo apenas nomes das env vars, nunca valores.

Incidente real em 2026-10-11: ao configurar `GrafanaLogs__Endpoint` e `GrafanaLogs__Headers` para `sharebook-api`, uma tentativa com gravação crua no banco quebrou o deploy. A correção foi remover as linhas ruins, recriar as variáveis pelo model do Coolify, limpar duplicatas e redeployar.

### Acompanhar a fila a partir do container OpenClaw (habitat 3)

Validado em 2026-09-17 (promoção do Angular 19, dev e prod). Duas armadilhas do `vps_ssh.py` que custam um ciclo cada:

- **Não colocar `sleep` no comando remoto.** O canal do paramiko tem timeout curto; `sleep 150; psql ...` estoura `socket.timeout` antes de responder. O polling fica do lado de cá: loop local chamando o script a cada ~30s, uma conexão por checagem, saindo no primeiro status terminal (`finished`, `failed`, `cancelled`). Build de Angular SSR leva ~3 min.
- **O output do script termina com linha vazia.** `... | tail -1` devolve string vazia e um `case` que testa `in_progress|queued` sai na primeira volta achando que terminou. Usar `grep -v '^$' | tail -1`.

Padrão que funcionou:
```bash
for i in $(seq 1 18); do
  s=$(python3 playbooks/_shared/scripts/infra/vps_ssh.py --prefix VPS_HOSTGATOR_SSH \
      --cmd "docker exec coolify-db psql -U coolify -d coolify -Atc \"select status from application_deployment_queues where deployment_uuid='UUID'\"" \
      2>/dev/null | grep -v '^$' | tail -1)
  echo "$(date +%H:%M:%S) $s"
  case "$s" in in_progress|queued) sleep 30;; *) break;; esac
done
```

Teste de 404 real na validação funcional: desde o `@angular/ssr` 19, `CommonEngine` sem `allowedHosts` cai silenciosamente em CSR e a home continua 200 com HTML plausível. `curl -D - https://HOST/rota-inexistente` precisa devolver `HTTP/2 404` com `<title>Página não encontrada | ShareBook</title>` — só isso prova que o SSR está de pé.

## Invalidação manual do cache SSR do frontend

### Quando usar

Usar quando Raffa pedir para **"limpar o cache do front"**, **"invalidar o cache SSR"** ou **"forçar a atualização da Home/PDP"**. É uma operação manual do agente; não há integração automática com o backend.

O endpoint público aceita somente `POST` autenticado por token. Sem token — ou com token inválido — ele devolve `404`. O token canônico fica fora do Git, no `.env` privado do `sharebook-agent` como `SSR_CACHE_INVALIDATION_TOKEN`.

### Executar

No habitat que contém o `.env` do agente, carregar o segredo sem imprimi-lo e chamar o frontend de produção:

```bash
set -a
. /data/workspace/sharebook-agent/.env
set +a
curl --fail --silent --show-error --output /dev/null --write-out '%{http_code}\n' \
  --request POST 'https://www.sharebook.com.br/_internal/ssr-cache/invalidate' \
  --header "X-SSR-Cache-Token: $SSR_CACHE_INVALIDATION_TOKEN"
```

O resultado esperado é `204`. O endpoint remove o HTML SSR da Home, as PDPs e o cache de dados SSR; não altera dados do catálogo.

### Validar

Fazer uma requisição pública à Home logo depois e conferir `X-SSR-Cache: MISS`:

```bash
curl --silent --show-error --head 'https://www.sharebook.com.br/' | tr -d '\r' | rg -i '^x-ssr-cache:'
```

A primeira resposta depois da limpeza precisa ser `MISS`; consultas posteriores podem voltar `HIT`. Nunca registrar ou imprimir o token em logs, saída de ferramenta, memória ou Git.

### Limite atual

O cache vive na memória do processo Node. A operação cobre a réplica atual do `sharebook-frontend`; se o frontend passar a ter múltiplas réplicas, será preciso disparar a invalidação em todas elas ou usar uma versão de cache compartilhada.

## Containers que merecem atenção
- `coolify`: aplicação web do painel. Primeiro suspeito em lentidão da interface.
- `coolify-proxy`: Traefik/proxy reverso. Observar, mas não culpar no escuro.
- `coolify-db`: Postgres do Coolify. Pode pesar em telas mais carregadas.
- `coolify-redis`, `coolify-realtime`, `coolify-sentinel`: suporte e observabilidade.

## Coleta para lentidão do painel
- Medir `docker stats --no-stream` dos containers do Coolify.
- Medir tempos de resposta locais com `curl` para o painel via `127.0.0.1:8000`.
- Correlacionar navegação real com CPU do `coolify`.
- Ler logs recentes de `coolify`, `coolify-proxy` e `coolify-db`.

## Autópsia retrospectiva com Coolify Sentinel

Use quando um incidente já passou e a pergunta é **quem pressionou a VPS**.
O `coolify-sentinel` guarda histórico local de host e containers em
`/data/coolify/sentinel/metrics.sqlite`; ele pode sobreviver à substituição do
container da aplicação e, por isso, recupera uma parte importante de uma janela
que os `docker logs` já perderam.

### Ler sem expor o token

O endpoint do Sentinel fica interno ao container e usa o `TOKEN` dele. Nunca
inspecionar as envs nem copiar o token para o terminal. Execute a consulta de
dentro do próprio container:

```bash
docker exec coolify-sentinel sh -c \
  'curl -fsS -H "Authorization: Bearer $TOKEN" \
  "http://127.0.0.1:8888/api/cpu/history?bucket_ms=60000"'
```

Trocar `cpu` por `memory`, `load` ou `network` para o host. Para containers,
descobrir as chaves em `/api/containers/current` e consultar
`/api/container/<id>/cpu/history` ou `/api/container/<id>/memory/history`.
`bucket_ms` reduz a resposta, mas não cria precisão que não foi coletada.

### Roteiro de investigação

1. Converter a janela do incidente para UTC. O relato operacional costuma vir
   em BRT; o Sentinel usa epoch/UTC.
2. Comparar o ponto anterior, o minuto crítico e os dois minutos de recuperação
   para host, frontend/SSR, API, Postgres e proxy.
3. Procurar primeiro por **deltas**, não apenas pelo maior consumidor absoluto:
   CPU, RAM usada/disponível, load e rede. Um processo pesado em repouso pode
   ser inocente; quem saltou na janela é o candidato.
4. Cruzar o instante com Loki/Rollbar: uma rajada de SSR pode fazer frontend e
   API crescerem juntos, enquanto Postgres fica pressionado sem necessariamente
   saturar toda a CPU do host.
5. Registrar o que a série descarta e o que ela não consegue provar. Não somar
   percentuais de CPU de containers para obter CPU do host; são medidas de
   escopo diferente.

### Exemplo que mudou o diagnóstico

No incidente SSR de 2026-11-12 às 03:26 BRT, o host foi de 53% para 82,5% de
RAM usada; frontend e API responderam por quase todo o salto (cerca de 0,9 GiB
e 1,3 GiB, respectivamente). O host chegou a 43,8% de CPU e load-1 1,56 em
4 vCPU, portanto não havia saturação geral de CPU. Postgres trabalhou, mas a
série apontou uma tempestade curta SSR/API e fila de conexões, não uma VPS
inteira travada pelo banco. OpenClaw, browser e serviços auxiliares ficaram
estáveis naquela janela.

### Limites que não permitem inventar diagnóstico

- Conferir a cadência **observada** antes de concluir. Neste ambiente,
  `sentinel_metrics_refresh_rate_seconds=10`, mas a janela histórica do
  incidente retornou pontos de um minuto; isso descreve a onda, não os 22 s do
  estol.
- Sentinel traz CPU/memória por host/container, disco, rede e load, mas não
  uma série de I/O de swap, conexões/locks/slow queries do Postgres, nem
  correlação no Grafana Cloud.
- A retenção local configurada é curta (7 dias). Usar para investigação rápida;
  manter no Grafana as poucas séries necessárias para incidentes tardios:
  swap + I/O de swap do host, conexões do Postgres e correlação com latência/5xx.

## Teste de carga em produção

Promovido dos testes V1/V2 de 2026-11-13 (`backlog/done/protecao-sobrecarga-ssr.md`). A VPS é única: um teste mal desenhado é uma queda real paga pelo Raffa e pelos visitantes.

- **Só com autorização explícita do Raffa, rampa, dono presente e reversão registrada** antes de começar.
- **Gatilhos de parada numéricos e sustentados** (limiar + janela, ex.: "swap I/O acima de X por N amostras seguidas"). Um gatilho vago parou o primeiro V2 por uma única amostra de ruído.
- **Origem de dentro da VPS é otimista**: o gerador compete por CPU com o servidor. Preferir origem externa; se não houver, rodar com prioridade mínima e CPU fixada, e registrar a ressalva no resultado. O teste de origem externa foi feito em 2026-11-14 (`backlog/done/teste-carga-ssr-origem-externa.md`).
- **Probes humanos separados** durante a inundação de bots: o critério que importa é humano atendido (V2: 77/77 em 200), não só ausência de 500.
- **Separar os 503 por origem** (limitador vs. degradação; ver `../engineering/frontend.md`, "Proteção contra sobrecarga do SSR") antes de ler latência.
- Monitorar host além do app: no V2, o que parou o teste foi swap I/O; Postgres quase não trabalhou. Para autópsia depois do fato, ver a seção do Sentinel acima.
- **Ferramentas prontas** em `playbooks/_shared/scripts/infra/load_test/` (roteiro do V2, gatilhos, monitor por container via cgroup v2, status e análise). Começar sempre por `lt_run.py <dir> --seco` (60 s só de monitor): em repouso esta VPS já tem picos isolados de swap I/O de até 5–7 MiB/s, então gatilho de amostra única é falso positivo garantido.
- **A banda da origem vira o teto antes do servidor.** Em 2026-11-14, de uma conexão de ~8,3 MB/s, a etapa bot c=200 recebeu 9,4 MB/s e empatou entre 6/3 e 12/6: a fila foi no cliente. Registrar MB/s por etapa (o `lt_analyze.py` faz) e, para c=200 de verdade, usar origem na nuvem.
- **Trocar variável de runtime para um teste**: pelo model do Coolify (`EnvironmentVariable`, nunca SQL cru) e aplicar com `queue_application_deployment(..., commit: <SHA de 40>, restart_only: true, no_questions_asked: true)`, o mesmo do botão Restart: recria o container com a mesma imagem, ~30 s, e **esvazia o cache SSR**. Esperar `healthy` e uma PDP 200 antes de gerar carga (logo após o restart o proxy responde 503). Combinar com o Raffa, antes de começar, se a configuração do teste volta ou fica.

## Traffic Analytics do Sentinel: quem chegou à borda

Use quando a pergunta é **quem gerou a rajada**, quais URLs foram percorridas
e se o p95/4xx/5xx já era visível no Traefik. Ele complementa Grafana/Loki:
Sentinel explica a chegada na borda; Grafana/Loki explicam o que SSR, API e
Postgres fizeram depois.

### Consulta segura

O token e a porta pertencem ao container. Não os inspecionar nem copiá-los
para fora dele:

```bash
docker exec coolify-sentinel sh -c '
for path in \
  /api/traffic/overview \
  /api/traffic/paths?limit=20 \
  /api/traffic/breakdown/ip?limit=20 \
  /api/traffic/breakdown/agent?limit=20 \
  /api/traffic/breakdown/useragent?limit=20; do
  echo "=== $path"
  curl -fsS -H "Authorization: Bearer $TOKEN" \
    "http://127.0.0.1:$PORT$path"
  echo
done'
```

Para isolar uma aplicação, trocar `/api/traffic` por
`/api/resource/<app_uuid>/traffic`. Consultar primeiro `overview`, depois os
breakdowns por IP/agente/User-Agent/país/referer e, por último, `paths`.
`__other__` é um agregado Top-N: não inventar quais rotas estão nele. Para
uma campanha específica, recorrer ao access log bruto de curta retenção em
`/data/coolify/proxy/access.log`.

### Leitura correta dos números

- Chamadas **SSR -> API** que cruzam Traefik aparecem como IP de gateway
  Docker e User-Agent Node. São tráfego interno, não visitantes. Para estimar
  pessoas e crawlers externos, começar pelo recurso frontend e excluir essa
  origem; para API, cruzar com Loki/Grafana.
- IP completo está deliberadamente habilitado neste ambiente para permitir
  bloqueio rápido em incidente. Antes de bloquear, confirmar IP, cadência,
  paths, status e User-Agent: crawler legítimo e scanner oportunista têm
  tratamentos muito diferentes.
- Subdomínio dev público inevitavelmente recebe sondas de `.env`, credenciais
  cloud e Git. Um 404 prova que o arquivo não foi entregue, mas ainda pode
  gastar SSR/CPU e devolver HTML de fallback. Se dev não for necessário,
  prefira pará-lo; ao reativar, decidir conscientemente se continuará público
  ou terá controle de acesso.

### Parar uma aplicação sem dessintonizar o Coolify

Não usar `docker stop` isolado: o painel continua acreditando que a aplicação
está viva. Primeiro confirmar nome/UUID e saúde; depois usar a action nativa:

```bash
docker exec coolify php artisan tinker --execute='
$app = \App\Models\Application::where("name", "NOME-DA-APP")->firstOrFail();
$result = app(\App\Actions\Application\StopApplication::class)->handle($app);
if ($result) { throw new \RuntimeException($result); }
echo $app->fresh()->status;
'
```

Validar container alvo ausente, status `exited:*`, domínio indisponível e
produção 200. Em 2026-11-14, isso retirou `sharebook-frontend-dev` após uma
varredura automática de arquivos sensíveis; a produção permaneceu saudável.

Por padrão a action **apaga o container** (`docker rm -f`) e roda a limpeza do Docker. Para só parar, passar `dockerCleanup: false, removeContainers: false` no `handle`. Foi assim que `sharebook-frontend-dev` foi desativado em 2026-12-31, por decisão do Raffa: `dev.sharebook.com.br` responde 503 e isso é esperado. O auto-deploy da aplicação também foi desligado (`settings.is_auto_deploy_enabled = false`), então push em `develop` não a religa.

## Higiene recorrente de banco
- Analisar slow queries em produção deve virar rotina, não só reação quando alguém já está reclamando.
- Sem observabilidade mínima, discussão de performance vira opinião com fantasia de diagnóstico.
- Se o Postgres ainda não estiver guardando slow queries, priorizar isso cedo no ciclo operacional.
- Para o estágio atual do Sharebook, `log_min_duration_statement = 1000` é um bom ponto de partida: pega casos gritantes sem transformar log em lixão.
- `pg_stat_statements` continua valioso para análise agregada, mas não é pré-requisito para começar a enxergar consultas ruins de verdade.

## Testar credencial de banco — o falso verde do `trust`

O `pg_hba` deste Postgres tem `host all all 127.0.0.1 trust`. **Por loopback a senha é ignorada**: `psql -h 127.0.0.1` conecta com qualquer senha, inclusive uma errada. Testar credencial por ali dá verde sempre e não prova nada.

> **Isto não é vulnerabilidade — é o padrão da imagem oficial do `postgres`, e foi auditado em 17/08/2026.** O `trust` vale só para socket local, `127.0.0.1/32` e `::1/128`; todo o resto cai em `scram-sha-256`. O container roda em rede bridge (`coolify`), então o loopback dele é namespace próprio: o `127.0.0.1` de outro container **não** alcança o Postgres (testado). A porta não está publicada no host. Para explorar o `trust` é preciso já executar código dentro do container — na prática, já ser root na VPS, e root não precisa de senha de Postgres para nada.
>
> **Não trocar essa linha para `scram`.** É ela que faz `docker exec ... pg_dump -U postgres` funcionar sem senha, que é como o backup do Coolify roda. Mexer ali troca uma não-vulnerabilidade por backup quebrado.
>
> O risco real nunca foi o `trust`: era `host all all all scram-sha-256` somado ao toggle de exposição pública do Coolify ligado. Com o toggle desligado, senha vazada não é alcançável de fora.

Para exercitar a autenticação de verdade, usar o **IP do container**, que cai na regra `host all all all scram-sha-256` — a mesma que o mundo externo usa:
```
IP=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' <container>)
docker exec -e PGPASSWORD='<senha>' <container> psql -h $IP -U <user> -d <db> -tAc 'SELECT current_user'
```

**Todo teste de credencial precisa das duas pontas**: a senha certa conectando *e* uma senha errada sendo rejeitada. Sem a prova negativa, não dá para distinguir "a senha está certa" de "ninguém checou a senha".

Foi assim que o `trust` apareceu, em 17/08/2026: eu testava uma senha recém-rotacionada e a senha antiga passou junto. **Cuidado com a leitura desse sintoma** — a frase certa é "o teste não verificava senha nenhuma", não "a senha antiga ainda funciona". O defeito estava no teste, não no banco; a senha antiga era rejeitada normalmente pelo caminho `scram`. Descrever isso errado gera susto de segurança à toa.

Mesma classe do backup que reportava `success` gerando arquivo de 1 KB: verde que não mede o que se pensa que mede.

## Leitura segura do Postgres da aplicação
- Antes de consultar tabelas, confirmar `current_database()` e `current_user`.
- Se `pg_tables` ou `information_schema` voltarem vazios de forma suspeita, desconfiar primeiro do usuário usado no `psql`, não da base.
- No ambiente atual, para reconhecimento de schema funcionou melhor usar o usuário administrativo do container (`$POSTGRES_USER`) do que insistir no usuário da aplicação.
- Consultas iniciais úteis:
- `select schema_name from information_schema.schemata order by schema_name;`
- `select schemaname, tablename from pg_tables where schemaname not in ('pg_catalog','information_schema') order by schemaname, tablename;`
- Em leitura operacional, selecionar só as colunas necessárias e limitar linhas. Nada de `select *` preguiçoso.

## Slow query log no Postgres da app
- No ambiente atual, o Postgres da aplicação:
- usa `log_destination = stderr`
- está com `logging_collector = off`
- roda em container Docker com rotação `json-file`, `max-size=10m`, `max-file=3`
- Tradução prática: slow query log vai para o log do container; a retenção real depende do volume, não de uma política bonita por dias.
- Para habilitar captura dos casos gritantes sem restart, usar o usuário administrativo do container e aplicar:
- `alter system set log_min_duration_statement = 1000;`
- `select pg_reload_conf();`
- Validar com:
- `show log_min_duration_statement;`
- Teste de fumaça recomendado:
- rodar `select pg_sleep(1.2);`
- confirmar no `docker logs` uma linha com `duration: ... statement: select pg_sleep(1.2);`
- Não tentar fazer `ALTER SYSTEM` com o usuário da aplicação; no ambiente atual ele não tem permissão.
- Não empilhar `ALTER SYSTEM` com outras queries no mesmo `psql -c`; isso falha com `cannot run inside a transaction block`.
- Se a intenção for histórico de ocorrências reais, `log_min_duration_statement` resolve.
- Se a intenção mudar para ranking agregado das queries mais caras, aí sim complementar com `pg_stat_statements`.

## Estol do host: timeout de leitura do Npgsql (2026-12-09)

**Em uma linha:** `NpgsqlException: Exception while reading from stream` + `TimeoutException: Timeout during reading attempt` (Rollbar mostra "transient failure" em dois itens do mesmo segundo) é, até prova em contrário, **pausa do host/VPS**, não problema do Postgres nem pool esgotado (pool esgotado seria "timeout while getting a connection from the pool").

**Caso real, 2026-12-09, 18:51 BRT (21:51 UTC):** `OnboardingEmailSender` via `JobExecutor` (Google Cloud Scheduler) perdeu o INSERT. Investigação só de leitura (OpenClaw) provou: sem restart, recovery ou OOM do Postgres (`RestartCount=0`, `OOMKilled=false`); sem deploy, backup ou auto-update na janela; rede sem pico. Load-1 do host foi de ~0,2 para 14,7 com CPU em 15% e memória em 54%, ou seja, espera bloqueante/I/O, não saturação. O healthcheck do Docker já falhava 23 s antes do erro, e o checkpoint do Postgres levou 52 s (0,6 s de escrita, 0,006 s de fsync; o resto foi espera). O `JobExecutor` voltou ao normal às 18:55. Uma única ocorrência em 14 dias de Loki.

**Causa última não provada.** Hipótese mais forte: latência de disco/hypervisor da VPS. Não há histórico de I/O por dispositivo, swap I/O ou PSI, e na ocasião o slow query log estava desligado (`log_min_duration_statement=-1`) e `pg_stat_statements` não estava instalado.

**Decisão do Raffa (2026-12-10):** não ligar retry do EF por causa deste único evento. A observabilidade mínima de Postgres foi habilitada posteriormente, sob solicitação explícita, na seção seguinte. **Ficar de olho: se repetir, abrir chamado com a HostGator**, levando horário em UTC, a janela e este caso como referência. Antes de abrir, reunir de novo: `docker inspect` (restart, OOM), fila de deploy e backups do Coolify na janela, Loki, e a cadência do `JobExecutor` em `JobHistories`.

**Efeito no job:** o trabalho do `OnboardingEmailSender` já estava persistido; a falha foi ao gravar o histórico, e a rodada seguinte (5 min) se recupera sem reenviar e-mail. Alerta duplicado no Rollbar para o mesmo erro (log do EF + log do job) é esperado.

### Estado aplicado em produção — 2026-12-10

- Ajustado sem restart, com `ALTER SYSTEM` executado isoladamente e seguido de `select pg_reload_conf();`:
  - `log_min_duration_statement`: `-1` → `1s`.
  - `log_lock_waits`: `off` → `on`.
- Validação: os dois `SHOW` retornaram os valores novos; o container permaneceu `running/healthy`, sem restart e sem OOM. A fumaça `select pg_sleep(1.2);` gerou no log do container uma linha `duration: 1206.783 ms statement: select pg_sleep(1.2);`.
- Rollback de cada ajuste, se necessário (também um comando por vez): `alter system reset log_min_duration_statement;` ou `alter system reset log_lock_waits;`, seguido de `select pg_reload_conf();`.
- A rotação atual limita espaço, não tempo: `json-file` com `10m × 3` (até 30 MiB); no volume observado em 2026-12-10 ela continha cerca de **2.748 horas** de histórico, mas esse número cai se o volume de logs aumentar.

## Fricções reais já validadas
- PowerShell + `docker exec` + `psql -c` + aspas simples vira armadilha rápido. Quando a consulta ficar minimamente complexa, migrar para `--script-file`.
- Mesmo usando `--script-file`, ainda vale a regra acima: cada linha precisa ser um comando fechado. Não tratar esse arquivo como `.sh`.
- Em query de Postgres com `interval '12 months'`, `date_trunc('month', ...)` e afins, evitar `sh -lc 'psql ... -c "..."'` se a SQL também tiver aspas simples. O shell remoto tende a fechar cedo e transformar diagnóstico simples em circo.
- `Set-Content -Encoding utf8` no Windows pode colocar BOM no arquivo temporário e quebrar o `vps_ssh.py` ao imprimir o comando. Para `--script-file`, gravar UTF-8 sem BOM.
- Container com nome aleatório do Coolify parece bagunça, mas é só o padrão dele. Descobrir dependências reais via `docker inspect`, não no chute.
- Para validar job semanal, cruzar três coisas: agenda no código, `JobHistories` e dados reais na janela consultada pelo job.
- `MailSender` saudável com fila vazia não prova nem reprova problema em job semanal. São sinais diferentes.

## Heurística validada
- Se a interface web do Coolify estiver lenta, o primeiro ajuste candidato é CPU do container `coolify`.
- `coolify-proxy` não deve ser alterado primeiro sem evidência.
- Só subir CPU do `coolify-db` se ainda houver lentidão depois de aliviar o `coolify`.
- Para desempenho de banco, começar por observabilidade simples e útil: slow query log com threshold conservador antes de inventar tuning no escuro.

## Limites operacionais conhecidos
- Existe script de boot/cron em `/usr/local/bin/limitar-coolify.sh`.
- Sempre conferir esse script antes de alterar CPU, porque qualquer mudança manual pode sumir no reboot.
- Se um limite for alterado ao vivo com `docker update`, persistir a mudança também no script.
- Desde 2026-12-31 o script também limita memória e CPU do OpenClaw e do browser, para um experimento não derrubar a produção.
- Container recriado perde o limite até a próxima cron (a cada 6 horas). Depois de recriar, rodar o script na hora.

## Fluxo recomendado para tuning
1. Coletar baseline com `docker stats`, `curl` e logs.
2. Pedir navegação real do usuário enquanto mede.
3. Identificar o container que satura primeiro.
4. Aplicar ajuste mínimo viável.
5. Validar novamente durante navegação real.
6. Persistir o ajuste no script operacional correspondente.

## Backup agendado — "success" não prova backup

Descoberto em 2026-08-17, valendo desde pelo menos setembro de 2025.

O backup agendado do Postgres da aplicação estava com `databases_to_backup = postgres` — o banco de manutenção **vazio**, não os bancos reais. Rodava toda noite, subia para o bucket e gravava `success`. Todos os arquivos tinham exatamente **1055 bytes**. Durante cerca de um ano não existiu backup de dado real, e o painel afirmava o contrário.

**Regra: status `success` de backup não é evidência. Tamanho é.** Um dump do `sharebook` tem dezenas de MB; qualquer coisa na casa dos KB é banco vazio.

Conferir com:
```
docker exec coolify-db psql -U coolify -d coolify -At -F" | " -c "select id, enabled, frequency, databases_to_backup from scheduled_database_backups"
docker exec coolify-db psql -U coolify -d coolify -At -F" | " -c "select created_at, status, size, filename from scheduled_database_backup_executions order by id desc limit 5"
```

`databases_to_backup` é lista separada por vírgula. Valor correto neste ambiente:
`sharebook,sharebook_importer,pegasus_core,simula_plus`

Forçar uma execução real para validar:
```
docker exec coolify php artisan tinker --execute='$b = \App\Models\ScheduledDatabaseBackup::find(1); \App\Jobs\DatabaseBackupJob::dispatchSync($b); echo "OK";'
```

Ordens de grandeza esperadas hoje: `pegasus_core` ~76 MB, `sharebook` ~37 MB, `sharebook_importer` ~5 MB, `simula_plus` ~62 KB.

Vale generalizar a desconfiança: qualquer rotina que reporta sucesso sem nunca ter sido restaurada é candidata ao mesmo defeito.

## Backup das imagens (wwwroot) — backup de diretório

As capas dos livros vivem **só no disco da VPS**, em `/data/coolify/applications/sharebook-wwwroot/Images/Books` (~2.900 arquivos, 1,1 GB). O banco guarda apenas o nome do arquivo em `Books.ImageSlug`; a imagem é servida por `https://api.sharebook.com.br/Images/Books/<slug>`. **Não estão no S3 do Sharebook** — lá ficam os PDFs.

**O bind persistente deve montar somente `Images/Books`, nunca o `wwwroot` inteiro.** Em 2026-10-28, o mount de `/data/coolify/applications/sharebook-wwwroot` para `/app/wwwroot` encobriu todos os assets publicados pela imagem, inclusive as quatro artes de onboarding, que passaram a responder `404` embora estivessem no commit e no `dotnet publish`. A configuração correta é origem `/data/coolify/applications/sharebook-wwwroot/Images/Books` para destino `/app/wwwroot/Images/Books`. Antes de encerrar um ajuste desse tipo, validar o mount com `docker inspect`, listar os arquivos publicados no container e testar as URLs públicas relevantes.

Até 2026-08-17 não existia backup nenhum delas. O `wwwrootbackup.zip` que morava dentro da própria pasta não era backup: era o pacote de *restore* usado para trazer as imagens na migração de setembro/2025 (confirmado no `.bash_history`). Nome de backup, função de veículo, e guardado no disco que deveria proteger.

Configurado via Coolify 4.3.x: **Persistent Storage → o mount → Configure Backup**. Grava em `scheduled_volume_backups` / `scheduled_volume_backup_executions`.

**Armadilha da interface**: marcar "Save to S3" sem que o combo de storage persista deixa `save_s3=false` e `s3_storage_id=null`. O job roda, gera o `.tar.gz` **no disco local**, e reporta `success`. Mesmo teatro do backup de banco. Conferir sempre no banco, não na tela:
```
docker exec coolify-db psql -U coolify -d coolify -At -F" | " -c "select save_s3, s3_storage_id, retention_amount_locally from scheduled_volume_backups"
docker exec coolify-db psql -U coolify -d coolify -At -F" | " -c "select id, status, size, s3_uploaded from scheduled_volume_backup_executions order by id desc limit 3"
```
`s3_uploaded = true` é o campo que importa; `status = success` não distingue local de remoto.

Disparar execução manual:
```
docker exec coolify php artisan tinker --execute='$b = \App\Models\ScheduledVolumeBackup::find(1); \App\Jobs\VolumeBackupJob::dispatchSync($b); echo "FIM";'
```

**Verificação final que vale (olhar dentro do bucket, não confiar em flag)** — script PHP montando um disk com a credencial que o Coolify já tem, executado por stdin (`php artisan tinker <arquivo>` cai no REPL interativo em vez de executar):
```
docker cp script.php coolify:/tmp/x.php && docker exec -i coolify sh -lc 'php artisan tinker < /tmp/x.php'
```
No script: `\App\Models\S3Storage::find(1)`, montar `config(['filesystems.disks.verif' => [...]])` e listar com `\Storage::disk('verif')->allFiles()`.

Tamanho esperado do tar.gz: ~1,16 GB. Qualquer coisa muito menor é backup vazio.

## Retenção remota — lifecycle do GCS, não dupla retenção no Coolify

Validado em 2026-08-22 no bucket `pegasus-coolify-backups`.

O storage é Google Cloud Storage acessado pelo Coolify pela API S3-compatível. A expiração remota pertence ao próprio bucket: existe uma regra nativa de Object Lifecycle Management com ação `Delete` e condição `Age = 60` dias.

Não manter uma segunda retenção S3 no Coolify para esse bucket. A combinação gerava, a cada execução do `CleanupInstanceStuffsJob`, o erro genérico `One or more S3 backup files could not be deleted`, embora upload, leitura e `DeleteObject` direto funcionassem. A configuração operacional correta é:

- lifecycle do GCS: `Delete` após 60 dias;
- retenção S3 do backup de banco no Coolify: amount, days e max storage iguais a zero;
- retenção S3 do backup de volume no Coolify: amount, days e max storage iguais a zero;
- retenção local continua independente e pode permanecer ativa.

No código do Coolify, três critérios remotos em zero fazem `deleteOldBackupsFromS3()` retornar sem tentar apagar. Isso elimina o ruído sem afetar a geração nem o upload dos backups.

Para confirmar o TTL, não confiar cegamente no parse do AWS SDK: a resposta XML do GCS com `<Condition><Age>60</Age></Condition>` pode aparecer como `Rules: [[]]`, porque `Age` é específico do formato XML do GCS. Ler a resposta XML bruta ou conferir a política diretamente no GCS.

Validação mínima depois de qualquer mudança:

1. confirmar a regra nativa `Delete / Age 60` no bucket;
2. confirmar os seis critérios remotos do Coolify em zero;
3. executar `CleanupInstanceStuffsJob` de forma controlada;
4. comparar o timestamp do último erro antes e depois da execução;
5. confirmar que os uploads continuam habilitados e que a retenção local não foi alterada.

## O auto-update do Coolify mata backup em andamento

Descoberto em 20/08/2026, três dias depois da migração.

O Coolify vem com **auto-update ligado** (`instance_settings.is_auto_update_enabled = true`) e, por padrão, agendado no **mesmo minuto dos backups**: `auto_update_frequency = '0 0 * * *'`. Quando sai versão nova, ele **recria o container `coolify`** — e todo job que estiver rodando na fila naquele momento morre no meio.

O estrago não é óbvio, porque o backup não some: ele fica **pela metade**, na ordem em que os jobs foram despachados. Nas noites de 18 e 19/08:

| | 18/08 | 19/08 | 20/08 |
|---|---|---|---|
| `sharebook` | ok | ok | ok |
| `sharebook_importer` | ok | ok | ok |
| `pegasus_core` | morreu | morreu | ok |
| `simula_plus` | nem rodou | nem rodou | ok |
| volume das imagens (1,16 GB) | nem rodou | nem rodou | ok |

Os dois primeiros bancos, menores e mais rápidos, sempre passam. Quem paga é o final da fila — inclusive o backup de imagens, que é o mais caro de perder.

**Sinal diagnóstico**: execução com `status = failed` e `message = 'Marked as failed during Coolify startup - job was interrupted'`. Essa mensagem é escrita quando o Coolify **sobe**, não quando o job quebra — então a data do incidente pode ser dias antes de alguém notar. Confirmar cruzando com a criação do container:

```
docker inspect coolify --format 'created={{.Created}}'
```

Se o `Created` cair a segundos do início do backup, é isto. Em 19/08 o container foi criado às 00:00:46, dezoito segundos depois do dump começar — e a versão saiu de 4.3.6 para 4.3.9.

**Correção aplicada**: mover o auto-update para longe da meia-noite.

```
docker exec coolify-db psql -U coolify -d coolify -c "update instance_settings set auto_update_frequency = '0 4 * * *' where id = 0"
```

Não precisa restart: o agendador do Laravel relê a cada minuto. Validar no agendador, não no banco — e **lembrar que o `schedule:list` mostra em UTC**, enquanto o campo é gravado em horário local:

```
docker exec coolify sh -lc 'php artisan schedule:list --no-ansi' | grep UpdateCoolifyJob
```

Saída esperada: `0 7 * * *` para `UpdateCoolifyJob`, que é 07:00 UTC = 04:00 local. Ver `0 7` e concluir que ficou errado é o engano fácil aqui.

Ao escolher o horário novo, conferir o `crontab -l` do host: neste ambiente o `limitar-coolify.sh` roda `0 */6` (00, 06, 12 e 18h), então 4h da manhã é uma das poucas janelas realmente vazias.

**Generalização que vale para além do Coolify**: toda rotina que se auto-atualiza reiniciando a si mesma é incompatível com o horário em que ela também executa trabalho longo. Não é bug — é agenda mal desenhada, e o default é que sejam o mesmo minuto.

## Restore a partir do GCS — receita validada

Primeiro restore real, feito em 2026-11-14 no Windows local do Raffa (máquina confiável, com Docker) e aprovado por ele com o site restaurado no ar. Resultado e números em `backlog/done/restore-drill-backups.md`. Serve para o drill e para o desastre real: **restaurar sempre da cópia remota**, nunca da cópia local da VPS, porque no desastre a VPS não existe.

**Tempos medidos** (backups de 14/11, `sharebook` 52,6 MB, `sharebook_importer` 5,4 MB, capas 1,23 GB): download do GCS 2min29s, `pg_restore` 4 s + 1 s, extração das capas 10 s. A parte cara é baixar as capas; o banco volta em segundos.

### 1. Achar os objetos

O registro de execuções diz o nome; a chave no bucket é o mesmo caminho sem a barra inicial (`data/coolify/backups/...`).

```
docker exec coolify-db psql -U coolify -d coolify -At -F" | " -c "select id, created_at, status, size, s3_uploaded, database_name, filename from scheduled_database_backup_executions where database_name in ('sharebook','sharebook_importer') order by id desc limit 4"
docker exec coolify-db psql -U coolify -d coolify -At -F" | " -c "select id, created_at, status, size, s3_uploaded, filename from scheduled_volume_backup_executions order by id desc limit 2"
```

### 2. Baixar sem tirar a credencial do Coolify

Gerar URLs pré-assinadas de 30 min dentro do container `coolify` e baixar direto do GCS para a máquina de destino. A chave do bucket não sai do Coolify e o download não passa pela VPS. Script para o tinker, **sem a linha `<?php`** (pelo stdin o tinker dá `PARSE ERROR` com ela):

```php
$s = \App\Models\S3Storage::find(1);
config(['filesystems.disks.drill' => ['driver' => 's3', 'key' => $s->key, 'secret' => $s->secret,
    'region' => $s->region, 'bucket' => $s->bucket, 'endpoint' => $s->endpoint, 'use_path_style_endpoint' => true]]);
$disk = \Storage::disk('drill');
$objs = ['sharebook.dmp' => '<chave>', 'sharebook_importer.dmp' => '<chave>', 'capas.tar.gz' => '<chave>'];
$lines = [];
foreach ($objs as $name => $key) { $lines[] = $name . "\t" . $disk->temporaryUrl($key, now()->addMinutes(30)); }
file_put_contents('/tmp/drill_urls.tsv', implode("\n", $lines) . "\n");
echo "URLS_OK " . count($lines) . "\n";
```

```
docker cp script.php coolify:/tmp/x.php && docker exec -i coolify sh -lc 'php artisan tinker < /tmp/x.php'
docker cp coolify:/tmp/drill_urls.tsv /tmp/ && docker exec -u root coolify rm -f /tmp/x.php /tmp/drill_urls.tsv
```

Trazer o `.tsv` por SFTP, não imprimir as URLs na tela (cada uma dá acesso ao objeto por 30 min), baixar com `curl -f` e **apagar o `.tsv`**. Conferir que o tamanho baixado é idêntico ao `size` do registro. No mesmo script, `$disk->allFiles()` + `$disk->size($f)` lista o bucket para provar que o objeto existe remotamente.

### 3. Restaurar o banco

Mesma versão maior da produção (hoje `postgres:17-alpine`), container descartável, porta própria, só em `127.0.0.1`:

```
docker run -d --name sharebook-drill-pg -e POSTGRES_PASSWORD=<aleatória> -p 127.0.0.1:55432:5432 postgres:17-alpine
docker cp sharebook.dmp sharebook-drill-pg:/tmp/sharebook.dmp
docker exec sharebook-drill-pg createdb -U postgres sharebook
docker exec sharebook-drill-pg pg_restore -U postgres -d sharebook --no-owner --no-acl /tmp/sharebook.dmp
```

O dump é formato custom (`PGDMP`). `--no-owner --no-acl` evita depender dos roles de produção. **No Git Bash, exportar `MSYS_NO_PATHCONV=1`**: sem isso o `/tmp/...` do argumento vira caminho Windows e o `pg_restore` falha com "could not open input file".

**Prova do restore**: contar linhas por tabela no restore e na produção (leitura pelo `pg_tunnel.py`). As tabelas vivas andam depois do dump; a comparação que precisa bater exatamente é por corte de tempo, por exemplo `select count(*) from "Books" where "CreationDate" < '<início do dump>'`.

### 4. Restaurar as capas

`tar -xzf capas.tar.gz` extrai direto os arquivos (raiz = conteúdo de `Images/Books`, com `Thumbs/`). Provar com o banco: todo `Books.ImageSlug` tem arquivo, e uma amostra decodifica (`PIL.Image.open(...).load()`). Capa ausente no backup só é falha do backup se existir em produção (`https://api.sharebook.com.br/Images/Books/<slug>` 200).

### 5. Subir a aplicação contra o restore (validação humana)

Backend local apontando só para o banco restaurado, com SMTP, SQS, Rollbar e Grafana vazios (são vazios no `appsettings.json`), então nenhum e-mail sai para usuário real e nenhum log vai para produção:

```powershell
$env:ASPNETCORE_ENVIRONMENT="Development"; $env:ASPNETCORE_URLS="http://localhost:8000"; $env:DatabaseProvider="postgres"
$env:ConnectionStrings__PostgresConnection="Host=127.0.0.1;Port=55432;Database=sharebook;Username=postgres;Password=<...>"
$env:ConnectionStrings__ImporterPostgresConnection="Host=127.0.0.1;Port=55432;Database=sharebook_importer;Username=postgres;Password=<...>"
$env:TokenConfigurations__SecretJwtKey="<aleatória, base64 de 48 bytes>"; $env:ServerSettings__BackendUrl="http://localhost:8000"; $env:ServerSettings__FrontendUrl="http://localhost:4200"
dotnet run --no-build --no-launch-profile   # em ShareBook/ShareBook.Api, depois de dotnet build
```

- A API roda `Migrate()` na subida: altera só a cópia restaurada.
- Em Development as capas saem de `bin/Debug/net10.0/wwwroot/Images/Books`; copiar o conteúdo extraído para lá (fora do git).
- `dotnet restore` falhando com `NU1103` (versão estável "não encontrada") é índice local velho: `dotnet restore --no-http-cache`.
- O único erro esperado no log é o warmup do painel GA4, sem credencial.

Frontend: `npm run dev:ssr` (SSR contra `localhost:8000`, GA desligado), em http://localhost:4200. Sinal de que é o restore e não a produção: livros criados depois do dump não aparecem.

### 6. Descartar

O restore contém dados pessoais de usuários. Ao terminar: `docker rm -f sharebook-drill-pg`, apagar dumps, capas extraídas e a cópia em `bin/.../wwwroot/Images/Books` (voltar ao conteúdo do build), e fechar o `pg_tunnel.py`.

## Migração de VPS

Playbook completo (checklist proativo, DNS de três camadas, restore do Coolify entre caixas, GitHub App source quebrando silenciosamente) vive em `playbooks/infra/vps-migration.md`. Abrir aquela playbook antes de qualquer migração de VPS ou investigação que possa ter origem numa migração passada — não duplicar aqui.

## Criar aplicação nova via API do Coolify (sem UI)

Validado em 2026-09-17, provisionando `sharebook-frontend-dev` (preview de `develop` batendo na API de produção, antes de promover pra `master`).

### A API vem desligada por padrão
`instance_settings.is_api_enabled = false` é o estado normal deste ambiente. Sem ligar, todo endpoint `/api/v1/...` responde `{"success":true,"message":"API is disabled."}` com HTTP 403 — tem cara de problema de auth e é feature flag.

Mesmo protocolo do 5432: **ligar, usar, desligar**.
```sql
update instance_settings set is_api_enabled = true where id = 0;
-- ... chamadas à API ...
update instance_settings set is_api_enabled = false where id = 0;
```

### Achar a rota certa lendo o próprio código, não `route:list`
`php artisan route:list` quebra fora de contexto HTTP nesta versão (4.3.21) — não é confiável pra descobrir rotas aqui. Caminho que funcionou: `docker exec coolify sh -lc "grep -rn 'padrão' /var/www/html/routes/api.php"` e depois ler o método correspondente em `app/Http/Controllers/Api/ApplicationsController.php` direto no container.

O endpoint certo depende do tipo de fonte git da aplicação. Repo privado ligado via Github App (caso do Sharebook) → `POST /api/v1/applications/private-github-app`, **não** `/applications/dockerfile` (esse último é só pra Dockerfile "solto", sem repositório git nenhum, mesmo que o build pack final também se chame `dockerfile`).

Campos obrigatórios pra esse endpoint: `project_uuid`, `server_uuid`, `environment_name` (ou `environment_uuid`), `github_app_uuid`, `git_repository`, `git_branch`, `build_pack`. Úteis: `dockerfile_location`, `ports_exposes`, `domains`, `name`, `limits_memory`/`limits_cpus` (vale limitar app de dev pra não competir recurso com prod), `instant_deploy: true` (já enfileira o primeiro deploy sozinho).

UUIDs necessários, todos por leitura direta no Postgres do Coolify:
```sql
select uuid from projects;                              -- project_uuid
select uuid from servers;                                -- server_uuid
select uuid, name from github_apps;                      -- github_app_uuid (achar pelo nome certo)
```

### Token de API sem passar pela UI, sem vazar o valor
`User::createToken()` do Coolify depende de `session('currentTeam')->id`, que não existe em `tinker` via CLI — chamar direto quebra. Workaround: montar o token manualmente com a mesma lógica (o model `PersonalAccessToken` já tem `team_id` no `$fillable`), fixando `team_id = 0` (Root Team, único time deste ambiente):
```php
$user = \App\Models\User::find(0);
$prefix = config('sanctum.token_prefix','');
$entropy = \Illuminate\Support\Str::random(40);
$plain = $prefix.$entropy.hash('crc32b',$entropy);
$t = $user->tokens()->create(['name'=>'...','token'=>hash('sha256',$plain),'abilities'=>['write'],'expires_at'=>now()->addHour(),'team_id'=>0]);
echo $t->id.'|'.$plain;
```
O texto puro do token é um segredo efêmero e **não pode aparecer no output visível da sessão** — a regra do `.env` como único lugar com credencial vale também pra segredo de vida curta. Gerar, usar e revogar tudo dentro do **mesmo script remoto de uma linha só** (gerar token → chamar a API local `http://127.0.0.1:8000/api/v1/...` → apagar o token), transmitido como `echo <base64 do script> | base64 -d | sh` num único `--cmd` do `vps_ssh.py`. Assim nenhuma etapa intermediária passa pelo terminal do agente, só a resposta final da API (sem segredo dentro). Revogar no fim:
```php
\App\Models\PersonalAccessToken::where('id', <id>)->delete();
```

### Deploy manual ainda se aplica mesmo em app madura
O webhook do GitHub não enfileirou o deploy da promoção `develop → master` do `sharebook-frontend`, app que já existe e está configurada há meses — reforça que a causa é o webhook em si, não a aplicação ser nova. Seguir a receita já documentada em "Deploy manual quando o webhook não enfileira" (usar sempre o SHA completo de 40 caracteres).

## Dockerfile pode ficar defasado da engine declarada no repo

Descoberto em 2026-09-18, promoção da migração Angular 19→22 do `sharebook-frontend`.

Uma sessão anterior fixou `node >=24.15.0 <25` em `package.json`/`.nvmrc` como parte da migração, mas o `devops/Dockerfile` (as duas stages, build e runtime) continuou pinado em `node:20-*`. Nenhum teste local pegou isso: `npm ci`/`npm run build:ssr` rodaram no Node do host (22.23, acima do piso real do Angular CLI, `>=22.22.3`), então o build local "passou" mesmo com o Dockerfile desatualizado — só o build **dentro da imagem Docker** teria travado.

**Checagem obrigatória depois de qualquer mudança de versão de Node/engine em `package.json` ou `.nvmrc`**: abrir `devops/Dockerfile` e conferir se as tags `FROM node:X-*` (build e runtime) batem com o `engines.node`. Build local verde não prova nada aqui — ele usa o Node do PATH da sessão, não o da imagem.

Imagens confirmadas existentes no ECR público espelhado (`public.ecr.aws/docker/library/node`): `24-bookworm-slim` e `24-alpine`, mesmo padrão de nome que as tags `20-*` já em uso.

Container de produção do `sharebook-frontend` (app id 4) roda com o nome literal `sharebook-frontend` no `docker ps` — diferente do container de dev (app id 11, `sharebook-frontend-dev`), que leva o UUID da app como sufixo (`pwwrreeh1cecuit1lgl7jdjp-<timestamp>`). Filtrar `docker ps --filter name=<uuid>` funciona pra dev e falha silenciosamente (lista vazia) pra prod — usar `docker ps -a | grep -i frontend` quando o filtro por UUID não achar nada.

## O que registrar depois
- Em `sharebook-agent/sessions/`: diagnóstico, evidências, mudança aplicada e efeito percebido (memória episódica).
- Em `AGENTS.md`: apenas descobertas duráveis e heurísticas, nunca segredos.
