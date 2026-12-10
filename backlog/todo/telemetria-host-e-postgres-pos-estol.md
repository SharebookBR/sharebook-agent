# Telemetria do host e do Postgres para diagnosticar estóis

## Estado

**Baixa prioridade, registrado em 2026-12-10.** Decisão do Raffa: o estol de 2026-12-09 foi um soluço, sem custo de investigação extra (ver `playbooks/infra/coolify-vps.md`, seção "Estol do host: timeout de leitura do Npgsql"). Este item só guarda o que **não** foi feito e só volta à fila se o estol se repetir. Nesse caso, abrir também o chamado na HostGator.

## Parte barata (pedida ao OpenClaw em 2026-12-10)

Fase A, sem restart: `log_min_duration_statement`, `log_lock_waits` e demais parâmetros baratos do Postgres. **Não confirmada como executada até o OpenClaw reportar.** Quando reportar, o estado real e o rollback devem ficar em `playbooks/infra/coolify-vps.md`; atualizar esta seção então.

## O que ficou de fora

1. **Histórico de pressão e I/O do host no Grafana Cloud.** Faltou PSI (`/proc/pressure/*`), iowait, I/O por dispositivo (`diskstats`), swap in/out e load para provar ou descartar "disco/hypervisor". Caminho natural: Grafana Alloy já usado no frontend, com lista de permissão de métricas. **Risco:** estourar o limite de séries ativas do plano gratuito. Medir as séries atuais antes. O container do Alloy precisaria enxergar `/proc` e `/sys` do host (mounts e pid host), o que tem custo de segurança.
2. **`pg_stat_statements`.** Exige `shared_preload_libraries`, ou seja, **reiniciar o Postgres de produção** (downtime de segundos, escolher janela). Só vale se aparecer pergunta que o slow query log não responde (ranking agregado das queries caras). Qualquer parâmetro da Fase A que tenha exigido restart também cai aqui.

## Gatilho para retomar

Segundo estol (timeout de leitura do Npgsql ou checkpoint anormal). Então: chamado na HostGator com a janela em UTC e, junto, fazer o item 1, porque é ele que daria a prova que hoje falta.

## Evidência

- Investigação de 2026-12-09/10 (OpenClaw, só leitura): load-1 de ~0,2 para ~14,7 com CPU em 15%, healthcheck do Docker travado 23 s antes do erro, checkpoint de 52 s com 0,6 s de escrita. Uma única ocorrência em 14 dias de Loki.
- Relação: `todo/observabilidade-sharebook-epico.md` (telemetria geral) e `todo/investigar-pool-conexoes-e-limite-postgres.md`.
