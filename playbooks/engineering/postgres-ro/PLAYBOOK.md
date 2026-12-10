---
name: postgres-ro
description: Consultas read-only no Postgres de produção do Sharebook usando scripts oficiais (direto sem SSH e fallback via SSH). Use quando precisar responder métricas, top lists, auditoria de jobs, inspeção de schema/tabelas/colunas e diagnósticos de dados sem alterar produção.
---

# Sharebook Postgres RO

Executar consulta de banco com segurança e velocidade, sem improvisar SQL de risco.

## Workflow

1. Preferir caminho direto (sem SSH):
   - `sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_ro_query_direct.py`
2. Se o direto falhar por rede, usar fallback SSH pela HostGator; o script descobre o container Postgres da aplicação e executa o `psql` interno com o papel read-only, sem publicar a porta do banco:
   - `sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_ro_query.py`
3. Começar por descoberta mínima quando houver dúvida de schema:
   - tabelas (`information_schema.tables`)
   - colunas (`information_schema.columns`)
4. Rodar query final com projeção explícita (sem `SELECT *`) e `LIMIT` quando fizer sentido.
5. Entregar resultado em formato útil ao pedido (tabela curta, CSV, resumo executivo).

## Guardrails (hard)

- Apenas `SELECT`/CTE read-only.
- Nunca executar `INSERT`, `UPDATE`, `DELETE`, `ALTER`, `DROP`, `TRUNCATE`, `CREATE`.
- Não expor dado sensível bruto; resumir/mascarar quando necessário.
- Em dúvida de tabela/coluna, descobrir antes de consultar.

## Comandos canônicos

```bash
python3 sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_ro_query_direct.py --csv --sql "SELECT now();"
```

```bash
python3 sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_ro_query_direct.py --csv --sql "SELECT table_schema, table_name FROM information_schema.tables WHERE table_schema='public' ORDER BY 2;"
```

```bash
python3 sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_ro_query_direct.py --csv --sql "SELECT column_name FROM information_schema.columns WHERE table_schema='public' AND table_name='Books' ORDER BY ordinal_position;"
```

## Receitas prontas

Para consultas recorrentes, ler: `references/queries.md`.

## Dicas operacionais (RW, somente quando explicitamente autorizado)

> Este playbook é RO por padrão. Escrita em produção só com autorização explícita do usuário.

- Credenciais RW dedicadas no `.env`:
  - `SHAREBOOK_PROD_PG_RW_HOST`
  - `SHAREBOOK_PROD_PG_RW_PORT`
  - `SHAREBOOK_PROD_PG_RW_DATABASE`
  - `SHAREBOOK_PROD_PG_RW_USER`
  - `SHAREBOOK_PROD_PG_RW_PASSWORD`
  - `SHAREBOOK_PROD_PG_RW_SSLMODE`
- Antes de qualquer `UPDATE/DELETE`, rodar `SELECT COUNT(*)` com o mesmo `WHERE` para validar escopo.
- Preferir transação explícita (`BEGIN ... COMMIT`) e registrar query executada + contagem afetada.
- Após escrita, validar com query de verificação read-only e reportar antes/depois.
- Script recomendado para RW controlado: `sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_rw_exec.py`.
  - Exemplo seguro (com transação automática):
    - `python3 sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_rw_exec.py --sql-file /tmp/migracao.sql --yes`
  - Exemplo de verificação imediata:
    - `python3 sharebook-agent/playbooks/engineering/postgres-ro/scripts/sharebook_prod_pg_rw_exec.py --sql "SELECT count(*) FROM \"Books\";" --yes --csv`

## Limpeza recorrente de usuários de teste

Quando Raffa pedir para remover contas de teste, usar o script
`scripts/cleanup_test_users.py`. Ele é deliberadamente mais restritivo que SQL
ad hoc:

- no modo genérico, exige uma data inicial e pelo menos um trecho de identificação;
- oferece `--raffa-tests` para o conjunto explícito de aliases de teste de Raffa;
- exclui obrigatoriamente os e-mails protegidos definidos no `.env` privado;
- oculta nomes e e-mails, exibindo apenas contagens;
- faz **prévia por padrão**; somente `--yes` apaga;
- remove em uma única transação as contas e dados pessoais dependentes
  (endereços, solicitações, downloads, onboarding, bounces e auditoria);
- recusa automaticamente o escopo se encontrar livros doados ou participantes
  de meetup, pois podem envolver dados de outras pessoas.

O script se conecta por SSH e executa o `psql` **dentro** do container do
Postgres. Isso é intencional: o papel RW da aplicação não tem permissões sobre
todas as tabelas que precisam entrar na checagem de integridade. Nenhuma
credencial de banco é impressa ou transferida para fora da VPS.

Antes do primeiro uso, manter no `.env` canônico (nunca no Git) a variável
`SHAREBOOK_TEST_CLEANUP_PROTECTED_EMAILS`, com e-mails separados por vírgula.
O script falha fechado se ela estiver ausente ou vazia.

Para o modo dedicado, o `.env` também define
`SHAREBOOK_TEST_CLEANUP_RAFFA_TEST_EMAIL_PATTERN` (um padrão SQL `LIKE`, fora
do Git). Ele seleciona apenas esses aliases; `--since` é opcional nesse modo,
mas continua disponível para restringir a limpeza a uma data.

Exemplo para contas de teste criadas hoje por Raffa:

```bash
python3 playbooks/engineering/postgres-ro/scripts/cleanup_test_users.py \
  --since 2026-12-10 --match raffa

# Depois de conferir as contagens:
python3 playbooks/engineering/postgres-ro/scripts/cleanup_test_users.py \
  --since 2026-12-10 --match raffa --yes
```

Para limpar somente aliases de teste de Raffa:

```bash
python3 playbooks/engineering/postgres-ro/scripts/cleanup_test_users.py --raffa-tests

# Depois de conferir a prévia:
python3 playbooks/engineering/postgres-ro/scripts/cleanup_test_users.py --raffa-tests --yes
```

É possível repetir `--match` para alternativas, por exemplo `--match raffa
--match teste`. Após a remoção, confirmar por uma consulta RO que o mesmo
escopo retornou zero e verificar o health da API.
