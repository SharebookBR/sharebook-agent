# Rotacionar token de leitura do Prometheus

## Motivo

Uma credencial `metrics:read` do Grafana Cloud apareceu em uma saída de
diagnóstico local em 2026-12-20. Ela não concede escrita, mas permite consultar
as métricas históricas do Sharebook; deve ser tratada como exposta.

## Escopo

1. Criar uma credencial `metrics:read` substituta no Grafana Cloud.
2. Atualizar o `.env` canônico do harness e a variável de leitura usada pelo
   painel administrativo da API, sem registrar valores em Git.
3. Recriar a API para aplicar a configuração e validar a aba de engenharia.
4. Revogar a credencial anterior somente depois da leitura nova estar validada.

## Validação

- Consulta PromQL autenticada com a nova credencial retorna série do Postgres.
- API/painel continuam exibindo telemetria normalmente.
- A credencial anterior recebe rejeição de autenticação após a revogação.
