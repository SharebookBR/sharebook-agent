# Investigar consultas caras do Postgres

## Estado

**Futuro, sem intervenção autorizada.** Registrado em 2026-12-19 depois de a
aba Banco expor consultas com tempo total relevante. `pg_stat_statements` e o
coletor Alloy já estão ativos; o histórico começou agora. Não otimizar uma
consulta só porque aparece alta numa janela curta.

## Objetivo

Descobrir quais consultas têm custo recorrente de verdade, relacioná-las ao
fluxo de produto ou operação que as emite e decidir a menor correção que
elimine o desperdício sem piorar escrita, memória ou manutenção.

## Roteiro de investigação

1. Esperar uma janela representativa de uso (idealmente 7–14 dias) e ordenar
   por tempo total, chamadas e tempo médio; comparar as três medidas.
2. Usar o início da SQL normalizada na aba Banco e o `queryid` para localizar
   o endpoint, job ou consulta EF correspondente no código.
3. Confirmar impacto: volume, latência de rota, I/O, leituras sequenciais,
   temporários, locks e plano de execução. Não inferir causalidade só do
   ranking agregado.
4. Para cada ofensor, escolher entre reduzir chamadas, projetar menos dados,
   corrigir paginação/filtro, cachear, reescrever a consulta ou criar/ajustar
   índice. Índice é hipótese, não reflexo.
5. Medir antes/depois no mesmo recorte e registrar o efeito colateral em
   escrita, tamanho e manutenção do banco.

## Limites

- Grafana/Mimir continua sendo a fonte histórica das métricas; SQL nunca vira
  rótulo de série.
- A SQL normalizada só é lida sob demanda no painel administrativo, por
  `queryid`; não copiar texto de consulta para logs, documentação pública ou
  cards do Grafana.
- Nenhuma migration, índice, alteração de query ou configuração de Postgres é
  autorizada por este item. Cada correção concreta vira proposta própria após
  a evidência.
- `EXPLAIN ANALYZE` executa a consulta: em produção só com escopo, limite e
  janela combinados; preferir réplica/local quando o custo não for trivial.

## Valor

Evita otimização cosmética e ataca o trabalho que realmente consome tempo no
banco — inclusive consultas rápidas chamadas milhares de vezes.

## Validação

- Top ofensores nomeados em linguagem de produto/técnica, não apenas por ID.
- Evidência que vincule cada um ao código e ao impacto observado.
- Para qualquer correção aprovada: comparação antes/depois e regressão da rota
  ou job correspondente.

## Relações

- `playbooks/engineering/postgres-slow-query-analysis/PLAYBOOK.md`
- `todo/observabilidade-sharebook-epico.md`
- `todo/investigar-pool-conexoes-e-limite-postgres.md`
- `todo/telemetria-host-e-postgres-pos-estol.md`
