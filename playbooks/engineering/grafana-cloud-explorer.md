# Grafana Cloud Explorer

Playbook para investigar Grafana Cloud no Sharebook sem vazar segredos. Este e o ponto de entrada unico para metricas, logs, OTLP, Prometheus/Mimir, Loki, queries e validacao operacional.

## Arquitetura de coleta

Desde 2026-12-19, a arquitetura aprovada e **um unico Grafana Alloy no host**.
Ele coleta sinais locais de containers Sharebook e, quando implantada, a telemetria
interna do Postgres. Nao criar um segundo Alloy por servico ou pelo banco: a VPS e
enxuta, e processos/credenciais duplicados nao trazem redundancia util.

O Grafana Cloud e a fonte de verdade: Loki para logs e Prometheus/Mimir para
metricas historicas. Alloy apenas coleta, transforma quando necessario e envia.
Aplicacoes produzem telemetria; elas nao assumem a responsabilidade de coletar o
estado do Postgres.

**Fronteira deliberada:** Alloy hoje coleta os logs do frontend e sera usado para
as metricas internas do Postgres. A API envia seus logs estruturados e metricas
por OTLP direto e permanece assim: passar seus logs pelo Alloy nao economiza um
processo e exigiria reconstruir `ClientIp`, `UserAgent` e demais campos a partir
do stdout. Reabrir essa escolha apenas com beneficio concreto e paridade validada.

## Use quando

- Raffa pedir Grafana Cloud, observabilidade, OpenTelemetry, OTLP, Prometheus, Mimir, PromQL, Loki, LogQL, logs da API ou Grafana Explore.
- A pergunta envolver latencia, P95/P99, saude da API, GC, heap, allocation rate, active series, cardinalidade, request logs, `ClientIp` ou `UserAgent`.
- For preciso validar se metricas ou logs do `sharebook-api` chegaram ao Grafana Cloud.
- For preciso separar ingestao aceita de dado realmente consultavel.

## Capacidade atual

- A API `sharebook-api` exporta metricas OpenTelemetry via OTLP direto para Grafana Cloud.
- A API exporta metricas HTTP de servidor, runtime e Kestrel; metricas de
  chamadas HTTP de saida (`System.Net.Http`/`http_client_*`) ficam
  deliberadamente fora do pipeline. Elas nao alimentam o painel de engenharia e
  geravam cardinalidade alta no plano Free. Nao reativa-las sem medir impacto e
  justificar um consumidor operacional concreto.
- A API `sharebook-api` envia logs Serilog via OTLP para Grafana Cloud Logs/Loki quando `GrafanaLogs__Endpoint` e `GrafanaLogs__Headers` estao configuradas no ambiente da aplicacao.
- O frontend `sharebook-frontend` envia `ssr_access` e `ssr_overloaded` por um
  container Grafana Alloy dedicado. O seletor de producao e
  `service_name="sharebook-frontend"`; `sharebook-frontend-alloy-test` foi
  apenas o rótulo da validacao inicial.
- Request logs usam `service_name="sharebook-api"` e carregam `ClientIp` e `UserAgent` como labels/metadata.
- Health checks bem-sucedidos (`/api/Operations/Ping`, `/hc`, `/health`) sao suprimidos do sink normal por design; falhas continuam relevantes.
- Nao ha Collector local nesta POC. Nao assumir Tempo/traces sem validar no stack.

## Alloy no host: estado atual e operacao

Desde 2026-11-14, Alloy e o unico coletor do frontend. A configuracao sem
segredo esta versionada em
`playbooks/engineering/analytics/assets/alloy-host.alloy`; os valores
ficam exclusivamente em `/opt/sharebook-frontend-alloy/alloy.env` (0600) no
host. O container usa imagem por digest, rootfs somente leitura,
`cap-drop=ALL`, `no-new-privileges`, tmpfs restrito e diretorio persistente de
posicoes.

O mesmo processo coleta os logs do frontend, as metricas internas do Postgres,
as metricas do host e de todos os containers Docker. Para cumprir esta ultima
parte, ele roda deliberadamente em modo `privileged` e recebe mounts do host
somente leitura, alem do runtime Docker. Essa elevacao foi aprovada pelo Raffa
em 2026-12-20; nao a replique por conveniencia em outro coletor.
O exporter usa o papel `sharebook_metrics`, com `pg_monitor`, e envia ao
Prometheus/Mimir a cada 30 s. O coletor `stat_statements` esta habilitado desde
2026-12-19, depois da ativacao planejada de `pg_stat_statements` no Postgres.
Ele traz estatisticas agregadas por consulta normalizada, sem registrar cada
execucao individual. Para obter `queryid`, o exporter le internamente a query
normalizada, mas o pipeline remove o label `query` antes do `remote_write`:
texto SQL nao sai da VPS para o Grafana. O DSN do exporter deve apontar para o banco da aplicacao
(`sharebook`), pois `pg_stat_statements` e uma extensao por banco; o banco
administrativo `postgres` nao serve para esse coletor. O papel de monitoramento
mantem `search_path=pg_catalog, public`: o segundo schema e necessario para a
funcao da extensao, sem ampliar privilegios. Ele tambem herda `pg_monitor`,
com `pg_read_all_stats` concedido explicitamente para ler os `queryid` de todas
as consultas sem conceder escrita ou superusuario. As metricas de
`pg_settings` e o coletor WAL ficam desligados: o primeiro e configuracao
quase estatica que consome series; o segundo exigiria privilegios alem de
`pg_monitor`. A selecao canônica no PromQL e
`service_name="sharebook-postgres"`; nao depender do nome aleatorio do
container ou do `job` legado do exporter.

Consultar com:

```logql
{service_name="sharebook-frontend"} |= "ssr_access"
{service_name="sharebook-frontend"} |= "ssr_overloaded"
```

Em uma virada de container/configuracao, comparar por minuto por ao menos 10
min o total de `ssr_access` em `docker logs --timestamps sharebook-frontend` e
no Loki antes de remover o coletor anterior. Nao existe monitor automatico de
promocao ativo: a verificacao precisa ser explicitamente executada.

`docker.sock` montado com `:ro` nao restringe a API Docker: quem monta o socket
pode listar, criar e remover containers. Em 2026-11-14 o Raffa cancelou o proxy
de `docker.sock` por simplicidade (duas pessoas cuidam do Sharebook) e aceitou
esse risco conscientemente, mantendo as mitigacoes atuais (imagem por digest,
rootfs read-only, `cap-drop=ALL`, `no-new-privileges`). Nao reabrir o proxy
como pre-requisito; se Alloy for ampliado a outros containers, reapresentar o
risco ao Raffa em vez de decidir sozinho.

Mudanca de variavel do Alloy (ex.: `ALLOY_SERVICE_NAME`) exige **recriar** o
container: `docker restart` nao rele o arquivo de ambiente. Foi isso que deixou
1h21 de logs de producao no rotulo de teste em 2026-11-13/14.

### Reproducao em uma VPS nova

Nao depender de memoria operacional. A configuracao sem segredo e o instalador
estao versionados em `analytics/assets/alloy-host.alloy` e
`analytics/scripts/deploy_alloy_host.sh`. Na migracao: restaurar `alloy.env`
por canal seguro com modo `0600`, copiar esses dois arquivos para
`/opt/sharebook-frontend-alloy/`, executar o instalador como root e validar no
Mimir `up{job="sharebook-vps"}` e `up{job="sharebook-containers"}`. O
container precisa continuar unico; nao criar node-exporter, cAdvisor ou um
segundo Alloy como atalhos de migracao.

Promtail chegou ao fim da vida em 2026-03-02; para novos coletores de log de
Docker, usar Grafana Alloy.

## Segredos e variaveis

Nunca imprimir valores de token, header `Authorization`, `.env` completo, Basic Auth ou base64 de credencial.

Variaveis canonicas no `.env`:

- `GRAFANA_CLOUD_OTLP_ENDPOINT`
- `GRAFANA_CLOUD_OTLP_INSTANCE_ID`
- `GRAFANA_CLOUD_OTLP_TOKEN`
- `GRAFANA_CLOUD_PROM_READ_TOKEN_NAME`
- `GRAFANA_CLOUD_PROM_READ_TOKEN`
- `GRAFANA_CLOUD_PROM_USER`
- `GRAFANA_CLOUD_PROM_REMOTE_WRITE_URL`
- `ALLOY_POSTGRES_MONITOR_PASSWORD`
- `GRAFANA_CLOUD_LOGS_OTLP_ENDPOINT`
- `GRAFANA_CLOUD_LOGS_OTLP_INSTANCE_ID`
- `GRAFANA_CLOUD_LOGS_OTLP_TOKEN`
- `GRAFANA_CLOUD_LOGS_LOKI_URL`
- `GRAFANA_CLOUD_LOGS_READ_USER`
- `GRAFANA_CLOUD_LOGS_READ_TOKEN`

Inventario seguro: listar somente nomes de variaveis. Para valores, carregar em memoria dentro do script e nunca ecoar.

O token de escrita Prometheus atual e o mesmo usado pela API para exportacao de
metricas OTLP. No arquivo de ambiente do Alloy ele recebe o nome
`GRAFANA_CLOUD_PROM_WRITE_TOKEN`; nao criar uma segunda credencial sem motivo.

## OTLP write vs Loki read

- OTLP e caminho de ingestao. Para logs, a URL sinal-especifica termina em `/otlp/v1/logs`.
- Loki e caminho de leitura. A query usa `GET <LOKI_URL>/loki/api/v1/query_range`.
- `204` no OTLP prova que o gateway aceitou o payload; nao prova que voce consegue consultar no Loki.
- O usuario/tenant do Loki pode ser diferente do instance id OTLP. Nao reaproveitar no chute; ler `GRAFANA_CLOUD_LOGS_READ_USER` ou o card Grafana Cloud Logs > Details.
- `401` no Loki quase sempre e `LOKI_URL`, user ou token `logs:read` errado.

## Validacao manual de logs

Preferir o helper compacto quando a tarefa for apenas consultar logs:

```bash
python3 playbooks/engineering/analytics/scripts/grafana_logs.py --since 30m --contains VALIDATION_ID --limit 20
```

Ele le `GRAFANA_CLOUD_LOGS_LOKI_URL`, `GRAFANA_CLOUD_LOGS_READ_USER` e `GRAFANA_CLOUD_LOGS_READ_TOKEN` do `.env` canonico, mascara/classifica `ClientIp` e evita despejar JSON bruto do Loki no contexto.

1. Criar um `validation_id` unico sem dados pessoais.
2. Enviar um log OTLP sintetico para `GRAFANA_CLOUD_LOGS_OTLP_ENDPOINT` com Basic Auth `GRAFANA_CLOUD_LOGS_OTLP_INSTANCE_ID:GRAFANA_CLOUD_LOGS_OTLP_TOKEN`, sem imprimir o header.
3. Esperar cerca de 30 segundos.
4. Consultar Loki com `GRAFANA_CLOUD_LOGS_LOKI_URL`, `GRAFANA_CLOUD_LOGS_READ_USER` e `GRAFANA_CLOUD_LOGS_READ_TOKEN`.

LogQL util:

```logql
{service_name="sharebook-api"} |= "VALIDATION_ID"
```

Busca mais ampla se o label de servico estiver em duvida:

```logql
{service_name=~".*"} |= "VALIDATION_ID"
```

Se o log aparece na ampla mas nao na primeira, o problema e label/mapeamento de `service.name`. Se nenhuma aparece, investigar tenant/token/endpoint antes de mexer na API.

## Validacao da API em producao

1. Confirmar o commit em producao no Coolify/container.
2. Confirmar que `GrafanaLogs__Endpoint` e `GrafanaLogs__Headers` existem no container novo, imprimindo apenas nomes de env, nunca valores.
3. Redeploy/restart e validar container `healthy`.
4. Confirmar `/api/Operations/Ping` com `200`.
5. Gerar 2 ou 3 chamadas reais com User-Agent unico, por exemplo `openclaw-logs-validation`.
6. Consultar Loki por `service_name="sharebook-api"` e o User-Agent de validacao.
7. Confirmar que chamadas de teste aparecem, que `UserAgent` aparece, que `ClientIp` existe e que health checks bem-sucedidos nao aparecem.

Cuidado: o sink Serilog pode falhar silenciosamente se endpoint ou credencial estiverem errados. Container saudavel nao prova envio de log.

## PromQL util

Postgres — conexoes ativas:

```promql
sum(pg_stat_database_numbackends{service_name="sharebook-postgres"})
```

Postgres — locks em curso:

```promql
sum(pg_locks_count{service_name="sharebook-postgres"})
```

Postgres — tamanho do banco:

```promql
sum(pg_database_size_bytes{service_name="sharebook-postgres"})
```

Postgres — cache hit em cinco minutos:

```promql
100 * sum(rate(pg_stat_database_blks_hit{service_name="sharebook-postgres"}[5m]))
/ clamp_min(
  sum(rate(pg_stat_database_blks_hit{service_name="sharebook-postgres"}[5m]))
  + sum(rate(pg_stat_database_blks_read{service_name="sharebook-postgres"}[5m])),
  1
)
```

Postgres — o exporter esta conseguindo coletar:

```promql
pg_exporter_last_scrape_error{service_name="sharebook-postgres"}
```

Allocation rate:

```promql
rate(dotnet_gc_heap_allocated_bytes_total{service_name="sharebook-api"}[5m])
```

GC collections por geracao:

```promql
sum by (gc_heap_generation) (
  rate(dotnet_gc_collections_total{service_name="sharebook-api"}[5m])
)
```

Heap por geracao:

```promql
sum by (gc_heap_generation) (
  dotnet_gc_last_collection_heap_size_bytes{service_name="sharebook-api"}
)
```

Fragmentacao por geracao:

```promql
sum by (gc_heap_generation) (
  dotnet_gc_last_collection_heap_fragmentation_size_bytes{service_name="sharebook-api"}
)
```

Pause rate de GC:

```promql
rate(dotnet_gc_pause_time_seconds_total{service_name="sharebook-api"}[5m])
```

Working set:

```promql
dotnet_process_memory_working_set_bytes{service_name="sharebook-api"}
```

RPS por rota:

```promql
sum by (http_route) (
  rate(http_server_request_duration_seconds_count{service_name="sharebook-api"}[5m])
)
```

P95 por rota:

```promql
histogram_quantile(
  0.95,
  sum by (le, http_route) (
    rate(http_server_request_duration_seconds_bucket{service_name="sharebook-api"}[5m])
  )
)
```

5xx por rota:

```promql
sum by (http_route, http_response_status_code) (
  rate(http_server_request_duration_seconds_count{
    service_name="sharebook-api",
    http_response_status_code=~"5.."
  }[5m])
)
```

## Leitura padrao

1. Comecar por janela ampla: 6h, 12h ou 24h.
2. Checar volume: RPS e top rotas.
3. Checar latencia: p95/p99 agregado e por rota.
4. Checar erros: 5xx e 4xx por rota.
5. Checar runtime: allocation rate, Gen0/Gen1/Gen2, heap, LOH/POH, pause time e working set.
6. Se houver erro de aplicacao, cruzar Loki/Grafana Logs com Rollbar.
7. Se houver investigacao de IP/user-agent, verificar se `ClientIp` e real; se vier privado/interno, tratar como problema de ForwardedHeaders/proxy, nao do sink Grafana.

## Armadilhas reais

- Nao assumir que usuario Loki e instance id OTLP sao iguais.
- Nao tratar `204` de ingestao como validacao ponta a ponta.
- Nao consultar endpoint OTLP como se fosse Loki.
- Nao editar env vars do Coolify com `insert/update` cru no banco: valores de `environment_variables.value` sao criptografados pelo model do Coolify.
- Nao imprimir header `Authorization=Basic ...`; montar em memoria.
- Nao confiar em `ClientIp` ate validar contra uma chamada externa conhecida.

## Dashboard recomendado

Grafana Dashboard ID `23179` - Dotnet Runtime Metrics.

Use como ponto de partida para runtime .NET e ajuste filtros para `sharebook-api` quando necessario.
