# Telemetria do host e do Postgres para diagnosticar estóis

## Estado

**Baixa prioridade, registrado em 2026-12-10.** Decisão do Raffa: o estol de 2026-12-09 foi um soluço, sem custo de investigação extra (ver `playbooks/infra/coolify-vps.md`, seção "Estol do host: timeout de leitura do Npgsql"). Este item só guarda o que **não** foi feito e só volta à fila se o estol se repetir. Nesse caso, abrir também o chamado na HostGator.

## Parte barata (feita pelo OpenClaw em 2026-12-10)

Fase A, sem restart, **concluída e confirmada**: `log_min_duration_statement` de `-1` para `1s` e `log_lock_waits` de `off` para `on`, com os dois `SHOW` conferidos e fumaça `select pg_sleep(1.2);` aparecendo no log do container. Postgres seguiu `running/healthy`, sem restart nem OOM. Estado aplicado e rollback estão em `playbooks/infra/coolify-vps.md` (seção "Estado aplicado em produção — 2026-12-10").

Limite conhecido: a rotação do log (`json-file` 10m × 3) limita espaço, não tempo. Havia cerca de 2.748 horas de histórico em 2026-12-10, número que cai se o volume de logs crescer. Se um segundo estol acontecer, olhar o slow query log e os lock waits da janela antes de qualquer outra coisa.

## O que ficou de fora

1. **Histórico de pressão e I/O do host no Grafana Cloud.** Faltou PSI (`/proc/pressure/*`), iowait, I/O por dispositivo (`diskstats`), swap in/out e load para provar ou descartar "disco/hypervisor". Caminho natural: Grafana Alloy já usado no frontend, com lista de permissão de métricas. **Risco:** estourar o limite de séries ativas do plano gratuito. Medir as séries atuais antes. O container do Alloy precisaria enxergar `/proc` e `/sys` do host (mounts e pid host), o que tem custo de segurança.
2. **`pg_stat_statements` (concluído em 2026-12-19).** A extensão foi ativada
   com restart planejado e o Alloy envia chamadas, tempo total, linhas e I/O ao
   Mimir a cada 30 s. O texto SQL permanece fora do Grafana; o painel
   administrativo só o lê sob demanda, por `queryid`. A investigação dos
   ofensores ficou separada em `investigar-consultas-caras-postgres.md`.

## Gatilho para retomar

Segundo estol (timeout de leitura do Npgsql ou checkpoint anormal). Então: chamado na HostGator com a janela em UTC e, junto, fazer o item 1, porque é ele que daria a prova que hoje falta.

## Evidência

- Investigação de 2026-12-09/10 (OpenClaw, só leitura): load-1 de ~0,2 para ~14,7 com CPU em 15%, healthcheck do Docker travado 23 s antes do erro, checkpoint de 52 s com 0,6 s de escrita. Uma única ocorrência em 14 dias de Loki.
- Relação: `todo/observabilidade-sharebook-epico.md` (telemetria geral) e `todo/investigar-pool-conexoes-e-limite-postgres.md`.
