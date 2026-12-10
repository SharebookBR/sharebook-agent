# Backend Sharebook

Playbook operacional para mudanças de backend no `sharebook-backend`, com foco especial em EF Core, migrations, deploy e validação local.

## Quando usar

- Alteração de entidade, `DbContext`, mapping ou migration
- Endpoint novo ou mudança de contrato de API
- Diagnóstico de falha de deploy do backend
- Bugs de startup ligados a banco, provider ou migrations

## Onde estão os logs

- **`EFLogs`** (Postgres) — auditoria de mudança de entidade (quem alterou o quê). Retenção indefinida.
- **`Logs`** (Postgres) — eventos operacionais/segurança marcados explicitamente (hoje: rate limit de download). IP, `Outcome`, jsonb `Properties`. Retenção 15 dias (job `CleanupLogsTable`).
- **Grafana Cloud Logs (Loki)** — desde 2026-10-11, a API envia request log e Information+ por OTLP (sink `Serilog.Sinks.OpenTelemetry`, `Logging/GrafanaLogsConfiguration.cs`). Cada log da requisição leva `ClientIp` e `UserAgent` (middleware `ClientIpLogContextMiddleware`, depois do `UseForwardedHeaders`). Consultar pelo playbook `grafana-cloud-explorer.md`, normalmente com `{service_name="sharebook-api"}`; retenção 14 dias no plano free. Só liga com `GrafanaLogs__Endpoint` (URL completa `.../otlp/v1/logs`) e `GrafanaLogs__Headers` (`Authorization=Basic ...`), credencial própria, separada da de métricas. Se a credencial estiver errada o sink falha em silêncio: a prova de que funciona é ver a linha no Grafana, não o container saudável. Health checks bem-sucedidos (`/api/Operations/Ping`, `/hc`, `/health`) são suprimidos de propósito (`RequestLogLevel`); só aparecem se der 5xx. Em 2026-10-12, tráfego público direto apareceu com IP público; chamadas SSR Node -> API continuaram privadas/internas, com IP real preservado no `ssr_access` do frontend.
- **`docker logs sharebook-api`** — request log bruto (Serilog console). Já sai com `ClientIp`/`UserAgent` depois do deploy de 2026-10-11, mas morre a cada deploy/restart (json-file): para janela anterior ao último deploy, usar o Grafana. Útil para startup e falhas locais do container. O Traefik (`coolify-proxy`) continua **sem access log**.
- **`JobHistories`** (Postgres) — uma linha por execução de job, com `IsSuccess`, `Details` e `TimeSpentSeconds`. O `JobExecutor` também grava a própria linha, então dá para ler a cadência real do agendador contando execuções por hora. É a fonte que diz se um job **concluiu**; o Rollbar só diz que ele estourou.
- **Rollbar** — só exceções nível Error+.
- **Timeout de leitura do Npgsql / "transient failure" no Rollbar** — antes de culpar pool ou query, ler `../infra/coolify-vps.md`, seção "Estol do host: timeout de leitura do Npgsql". Caso de 2026-12-09 foi pausa do host; se repetir, chamado na HostGator.

Health checks bem-sucedidos (`/api/Operations/Ping`, `/hc`, `/health`) são suprimidos dos logs normais por design. Se aparecerem no Grafana Cloud, checar se houve 5xx/exceção ou se o filtro mudou.

O sink do Rollbar tem filtro próprio em `ShareBook.Api/Logging/RollbarLogEventFilter.cs`. Eventos `Microsoft.EntityFrameworkCore.Database.Command` são a cópia de baixo nível de uma exceção registrada depois com a causa real e não devem abrir um segundo item. A violação conhecida de unicidade de `Users.Email` também é excluída quando aparece em `Microsoft.EntityFrameworkCore.Update`, porque o cadastro a converte em `409 Conflict`. O filtro é exclusivo do Rollbar: console e demais logs continuam recebendo os eventos. Não baixar globalmente o nível de `Microsoft.EntityFrameworkCore.Update`, pois isso esconderia falhas reais de persistência.

Ver `2026-07-22-logs-estruturados-postgres-e-incidente-eflogs.md` na memória episódica para o histórico de como a tabela `Logs` nasceu.

**Alerta repetido de job não é erro repetido — costuma ser o mesmo erro preso em loop.** `GenericJob.HasWork()` só para quando existe um `JobHistory` **de sucesso** posterior ao horário esperado. Um job que estoura nunca grava esse sucesso, então é reexecutado a cada rodada do `JobExecutor` (hoje, a cada 5 minutos) até o dia seguinte. Diante de dezenas ou centenas de ocorrências do mesmo item no Rollbar, a primeira pergunta não é "o que mudou para falhar tanto?" e sim "esse job chegou a concluir alguma vez?" — a resposta está em `JobHistories`. Efeito colateral a lembrar: se a exceção acontece no meio de um loop de envio, os destinatários processados antes dela recebem o e-mail de novo a cada retentativa.

**Confirmar recuperação de incidente**: silêncio de alerta (Rollbar sem novo e-mail, sem nova entrada) não é prova de recuperação — alertas por marco (ex: 1ª e 10ª ocorrência) podem simplesmente parar de notificar enquanto o erro continua. Confirmar contra evidência positiva: uma execução posterior bem-sucedida em `JobHistories` para jobs, ou uma entrada `Allowed`/sucesso equivalente em `Logs` para o fluxo afetado. Caso real em 2026-07-23 (`MeetupSearch` / autenticação Google).

## Regras práticas

- Rodar `git` sempre em `C:\REPOS\SHAREBOOK\sharebook-backend`.
- Se a mudança tocar domínio persistido, assumir que migration, snapshot, seed e testes podem ser afetados.
- Antes de culpar a feature, separar falha de build, falha de teste, falha de migration e falha de startup. Misturar isso só produz histeria.

## Fluxo padrão para mudança persistida

1. Ler entidade, map e contrato exposto.
2. Conferir impacto em:
   - `ShareBook.Domain`
   - `ShareBook.Repository/Mapping`
   - `ShareBook.Repository/Migrations`
   - `ShareBook.Api/ViewModels`
   - `AutoMapper`
   - seeds e testes
3. Fazer a mudança mínima coerente.
4. Validar com `dotnet test` ou, no mínimo, `dotnet build`.
5. Se houver deploy via container, pensar no startup real: `Database.Migrate()`, seed e health check.
6. Para tabela nova em Postgres, validar permissões do role da aplicação depois da migration. Não presumir herança automática de grants: checar acesso real e aplicar `GRANT SELECT, INSERT, UPDATE, DELETE` ou default privileges quando necessário. Caso real em 2026-09-10: `BookDownloadEvents` exigiu grant explícito para `sharebook_ai_rw` após deploy.

## Heurísticas de migration

- Se o EF gerar migration monstruosa mexendo em tudo, suspeitar primeiro de provider errado no design-time, não da sua alteração.
- Neste projeto, o design-time pode cair em `sqlserver` por default e gerar ruído falso. Conferir `ApplicationDbContextFactory` e `appsettings` antes de confiar cegamente no scaffold.
- Se a migration tiver sido criada no provider errado, remover e recomeçar. Não normalizar lixo.
- Se precisar fazer migration manual, patchar o snapshot com extremo cuidado e depois validar se o app sobe de verdade.
- `PendingModelChangesWarning` em runtime significa que modelo atual e snapshot versionado não batem. Isso pode derrubar a app no startup se o warning virar exceção.
- **Tabelas anteriores ao port SQL Server → Postgres têm index/constraint com prefixo `idx_17657_`** (nome físico real, não o nome de convenção do EF). A ferramenta de port renomeou constraint/index, mas manteve o nome da tabela limpo. Qualquer `RenameIndex`/`RENAME CONSTRAINT` manual em migration precisa confirmar o nome real via `pg_indexes`/`pg_constraint` em produção antes de escrever a migration — confiar na convenção (`IX_Tabela_Coluna`, `PK_Tabela`) derruba o container no startup (migration falha, transação reverte sozinha, mas o deploy fica em crash loop até corrigir). Incidente real em 2026-07-22 (rename `LogEntries` → `EFLogs`).
- **Toda migration precisa do par `.cs` + `.Designer.cs`.** Quem declara `[DbContext]` e `[Migration("id")]` é o Designer; sem ele o EF **não enxerga a migration**: `Migrate()` termina sem erro, o snapshot (já atualizado) bate com o modelo e nada avisa. Incidente real em 2026-10-14 (`RetireFacilitatorFromBooks` entrou na master só com o `.cs`; as colunas continuaram no banco e ninguém notou até alguém perguntar). Antes de commitar migration, conferir `git status` pelo par e rodar `dotnet tool run dotnet-ef migrations list`; para gerar, sempre `dotnet ef migrations add`, nunca escrever `.cs` à mão.
- **Drop/rename de objeto em migration: `IF EXISTS` ou nome real confirmado.** Segunda ocorrência da regra do `idx_17657_` (acima): em 2026-10-14 o `DropIndex("IX_Books_UserIdFacilitator")` gerado pelo EF derrubou a API em produção por ~27 min (`42704 index does not exist`, crash loop; `Migrate()` roda no startup e a transação reverte, então nada fica pela metade). O índice quase certamente existe em produção sob o nome físico `idx_17657_*` (hipótese coerente com o port, **não confirmada** porque a leitura do banco é bloqueada no habitat cloud). Hotfix: `migrationBuilder.Sql` com `DROP CONSTRAINT IF EXISTS` / `DROP INDEX IF EXISTS`; `DROP COLUMN` já leva índices e FKs da coluna junto no Postgres.
- **Teste de migration só contra schema "gerado pelas migrations" NÃO pega drift de produção.** O teste de 2026-10-14 passou limpo e produção caiu. Receita que pega: subir o Postgres local (ver `runtime/claude-code-web.md`), aplicar até a migration anterior, **simular o drift** (`DROP INDEX`/renomear o que o playbook diz que diverge) e aplicar a nova; testar também o `Down`. Para coluna com dado (ex.: `FacilitatorNotes` → `AdminNotes`), usar `RenameColumn`, não drop+add: o EF já detecta o rename quando o tipo é igual e preserva os dados.
- **Antes de escrever migration que remove objeto, abrir esta seção.** Em 2026-10-14 a regra já estava aqui e a sessão só a achou depois do incidente.
- **Receita atual do `dotnet ef` (2026-10-14, funcionou):** a ferramenta é fixada em `ShareBook.Api/.config/dotnet-tools.json` (10.0.11), então `cd ShareBook.Api && dotnet tool restore`; depois `DatabaseProvider=postgres ConnectionStrings__PostgresConnection="Host=localhost;Database=x;Username=x;Password=x" dotnet tool run dotnet-ef migrations add NOME --project ../ShareBook.Repository --startup-project . --no-build` (build antes). Rodar de dentro de `ShareBook.Repository` falha com `appsettings.json` não encontrado porque a factory lê o diretório corrente. Isso contradiz a nota abaixo sobre a env var, que pode estar desatualizada.
- **Env var `DatabaseProvider` não é honrada pelo `dotnet ef` no design-time neste projeto** (motivo não totalmente esclarecido — suspeita de como `HostFactoryResolver` resolve configuração para apps sem `IDesignTimeDbContextFactory`). Contorno: editar `appsettings.json` temporariamente (`DatabaseProvider: postgres` + connection string dummy sintaticamente válida), rodar o scaffold, reverter o arquivo depois. Não adianta só setar a env var no shell.
- **`dotnet ef migrations remove` falha se não houver conexão real** (tenta checar histórico aplicado no banco). Para descartar um scaffold ruim antes de decidir contra qual banco aplicar, apagar os dois arquivos da migration manualmente é mais simples do que forçar uma conexão só para isso.

## Lições da rodada de subcategoria

- Resolver `ApplicationDbContext` do root provider em teste de integração quebra com scoped service. Abrir `CreateScope()` no fixture.
- Controller herdado de `BaseCrudController` pode ficar com rota ambígua se você criar método novo com a mesma assinatura HTTP e deixar o herdado exposto.
- Mudança de contrato em categoria exige alinhar teste de integração. Não adianta deixar o teste esperando payload plano se a API agora devolve árvore.
- `POST /api/category` não aceita categoria filha sozinho se faltar mapping `CategoryVM -> Category`.
- Deploy “verde” não basta. Se a app cair no startup, o host público fica em `503` mesmo com build concluído.
- Quando a API quebra após deploy, olhar log de runtime mais recente antes de mexer no código de novo.
- `PendingModelChangesWarning` pode ser causado por snapshot stale, não só por entity nova sem migration.
- Migration manual sem `Designer.cs` é convite para drift silencioso na cadeia de migrations. Se criar migration na mão, materializar também o designer correspondente com o target model correto.
- Neste projeto, o `ApplicationDbContextModelSnapshot.cs` chegou a ficar atrás da própria migration `AddApprovedAtToBook`. Antes de culpar a migration nova, comparar o snapshot atual com o scaffold de probe.
- Para reproduzir erro real de startup local, às vezes é preciso destravar primeiro o bootstrap do ambiente `Development` com config mínima válida, como `TokenConfigurations:SecretJwtKey`.
- Se a API local ligada no banco certo subir e o host remoto continuar morto, usar a API local ou um utilitário temporário contra o mesmo Postgres ajuda a estabilizar o dado sem depender do deploy naquele minuto.

## Estrutura de projeto

```
ShareBook.Api/
  Controllers/      ← endpoints HTTP
  Configuration/    ← ServiceRepositoryCollectionExtensions.cs (registro de DI)
  Filters/          ← AuthorizationFilter, ValidateModelStateFilter
  Startup.cs        ← Configure<Settings>, JWTConfig, AddMemoryCache
ShareBook.Service/
  <Feature>/        ← IFeatureService.cs, FeatureService.cs, FeatureSettings.cs
ShareBook.Domain/   ← entidades, enums, validators
ShareBook.Repository/ ← repositórios, EF Core, migrations
```

## Padrão para novo endpoint admin

**1. Settings** (se precisar de configuração):
```csharp
// ShareBook.Service/<Feature>/<Feature>Settings.cs
namespace ShareBook.Service.<Feature>;
public class <Feature>Settings { public string MyKey { get; set; } }
```
```csharp
// Startup.cs
services.Configure<<Feature>Settings>(options => Configuration.GetSection("<Feature>").Bind(options));
```
Variável de ambiente no Coolify: `SECTION__Key` (duplo underscore = separador de seção).

**2. Service** — injetar `IOptions<Settings>` + `IMemoryCache` (já registrado no Startup):
```csharp
public class MyService(IOptions<MySettings> settings, IMemoryCache cache) : IMyService { }
```
Usar `AddSingleton` quando o serviço não tiver estado por request (ex: cache compartilhado).
Usar `AddScoped` para serviços que dependem de `DbContext` ou `IUnitOfWork`.

**3. Controller**:
```csharp
[Route("api/[controller]")]        // ← padrão do projeto. NÃO usar api/v1/
public class MyController : ControllerBase
{
    [HttpGet("action")]
    [Authorize("Bearer")]
    [AuthorizationFilter(Permissions.Permission.ApproveBook)] // admin only
    public async Task<IActionResult> Action() { ... }
}
```

**4. Registro em `ServiceRepositoryCollectionExtensions.cs`**:
```csharp
services.AddScoped<IMyService, MyService>();  // ou AddSingleton
```

## SMTP Rate Limit — Self-Healing Backoff

Padrão implementado para o `MailSender` em 2026-05-26.

**Problema**: Hostinger impõe rate limit global na conta SMTP. O Polly retry padrão tentava reenviar a mesma mensagem em loop, agravando o throttle.

**Solução**: interruptor global via `IMemoryCache` + backoff crescente.

```csharp
// Não retentar rate limit com Polly:
ShouldHandle = new PredicateBuilder().Handle<Exception>(ex =>
    ex is not SmtpCommandException smtp || !smtp.Message.Contains("Ratelimit"))

// Backoff global: constantes
const string RateLimitCacheKey = "smtp_rate_limit";
const int CycleMinutes = 5;
const int MaxBackoffCycles = 5; // 5, 10, 15, 20, 25 min

// No início de WorkAsync(): pular ciclo se em backoff
if (cache.TryGetValue(RateLimitCacheKey, out int cycles))
{
    Logger.LogInformation("SMTP em backoff. Ciclos: {cycles}. Pulando.", cycles);
    return; // IsSuccess=true, sem alarme no Rollbar
}

// Rate limit detectado — capturar ANTES do catch genérico:
catch (SmtpCommandException ex) when (ex.Message.Contains("Ratelimit"))
{
    int nextCycles = Math.Min((cache.TryGetValue(RateLimitCacheKey, out int c) ? c : 0) + 1, MaxBackoffCycles);
    cache.Set(RateLimitCacheKey, nextCycles, TimeSpan.FromMinutes(CycleMinutes * nextCycles));
    Logger.LogInformation("SMTP rate limit. Backoff por {min} min.", CycleMinutes * nextCycles);
}
```

**Regras**:
- **Sem nack**: ao tomar rate limit, não fazer nack da mensagem SQS — ela permanece na fila e será processada quando o backoff expirar. Ack (`DeleteMessageAsync`) só após envio bem-sucedido.
- **Sem alarme**: `LogInformation`, não `LogWarning`/`LogError`. Cenário self-healing não deve acionar Rollbar.
- **Queue depth**: logar profundidade da fila ao retomar o envio — visível em `/admin/jobs` sem precisar de frontend novo.
- O interruptor deve ser **global** (IMemoryCache), pois o rate limit é da conta inteira, não por mensagem.

## Reputação de entrega — sinais que não podem ser confundidos

Aceite SMTP, fila drenando, autenticação SPF/DKIM/DMARC e consultas pontuais a
DNSBLs demonstram saúde operacional e higiene básica; não demonstram entrega na
caixa de entrada. Inbox placement exige telemetria dos provedores (por exemplo,
Google Postmaster Tools e Microsoft SNDS) e acompanhamento de bounces por
provedor.

Para um SMTP próprio recente, manter cadência estável e gradual antes de
aumentar volume. Uma fila saudável ou capacidade técnica disponível não é
evidência suficiente para acelerar o envio. Registrar semanalmente volume,
sucesso, soft/hard bounces, rejeições e tendência da fila, sem classificar a
reputação como plenamente comprovada apenas por aceite SMTP.

## ImplicitUsings

Habilitado em todos os projetos desde 2026-06-01. Arquivos novos não precisam de `using System;`, `using System.Collections.Generic;`, `using System.Linq;`, `using System.Threading.Tasks;` etc.

## Comandos de validação úteis

```powershell
dotnet test C:\REPOS\SHAREBOOK\sharebook-backend\ShareBook\ShareBook.Test.Integration\ShareBook.Test.Integration.csproj -c Release --verbosity minimal
dotnet test C:\REPOS\SHAREBOOK\sharebook-backend\ShareBook\ShareBook.Test.Unit\ShareBook.Test.Unit.csproj -c Release --verbosity minimal
dotnet build C:\REPOS\SHAREBOOK\sharebook-backend\ShareBook\ShareBook.Api\ShareBook.Api.csproj
```

## Armadilhas conhecidas

### EF Core e Mapping
- **Propriedades Ignoradas**: Propriedades marcadas com `.Ignore()` no mapeamento (ex: `BookMap.cs`) NÃO são populadas pelo repositório genérico, mesmo que existam na entidade. Se precisar desses dados, use colunas persistidas (como `ImageSlug` em vez de `ImageUrl`).
- **Npgsql Resilience**: Ao ler colunas que podem ser `uuid`, `text` ou `varchar` no Postgres via Npgsql, prefira `reader.GetValue(i)?.ToString()` para evitar `InvalidCastException`.

### SQL bruto (`SqlQueryRaw`/`FromSqlRaw`)
- **Não terminar o SQL em `;`**. O EF Core compõe SQL adicional em cima do que foi passado (`SingleAsync`, `LIMIT`, paginação) — um `;` no fim quebra essa composição com "syntax error at or near ';'". Incidente real em 2026-07-24 no `DownloadLogsController`.
- **Parâmetro `DateTime` exige `Kind` explícito mesmo quando o SQL só usa `::date`**. Npgsql rejeita `DateTime.Kind=Unspecified` independentemente do cast do lado SQL — usar `DateTime.SpecifyKind(valor, DateTimeKind.Utc)` mesmo quando a intenção é só uma data de calendário, não um timestamp.

### Testes com `IMemoryCache` e relógio fake
- Se o teste fixar um relógio manual (`ISystemClock`/similar) numa data no passado enquanto o `MemoryCache` real usa `DateTimeOffset.UtcNow` para expiração, as entradas somem imediatamente e o teste falha de um jeito que parece bug de lógica mas é descompasso de relógio. Iniciar o relógio manual em `DateTimeOffset.UtcNow` e avançá-lo explicitamente dentro do teste, nunca fixar em uma data literal antiga.

### Connection pool do Npgsql vs. `max_connections` do Postgres
- **Incidente real em 2026-09-21**: a `sharebook-api` não definia `Maximum Pool Size` na connection string, então o Npgsql usava o default implícito de 100 — exatamente o `max_connections` do Postgres de produção. Uma única instância da API podia, sob pico/retry/crawler, tentar ocupar praticamente todos os slots do banco, derrubando outras conexões com `53300` ("remaining connection slots are reserved for roles with the SUPERUSER attribute" / "too many clients already").
- **Regra**: se `max_connections` do Postgres é N, o pool da aplicação nunca deve mirar N — precisa sobrar margem para administração, healthchecks e outras sessões/serviços que também conversam com o mesmo banco. Definir `Maximum Pool Size` explicitamente na connection string, nunca confiar no default implícito.
- **Idle alto no pool não é o problema** — `Connection Idle Lifetime` generoso (ex: 300s) é bom, porque reaproveita conexão em vez de abrir/fechar toda hora. O risco real é o teto do pool poder chegar perto do teto do banco, não a conexão ficar parada.
- Dados globais e pouco voláteis consultados em toda página pública via SSR (ex: contagem de categorias no footer) devem ser cacheados no backend (cache em memória com TTL, protegido contra thundering herd no vencimento com `SemaphoreSlim` estático) — cada render público não deveria virar query nova.

### Arquitetura e Persistência
- **Bancos Isolados**: O banco do Importador e o banco da App são isolados na VPS. **NÃO tentar fazer JOIN SQL** entre eles. A composição de dados deve ser feita na camada de Serviço através de **Enriquecimento em Lote** (coletar IDs e fazer uma única consulta via repositório).

- Teste paralelo no Windows pode travar DLL em `obj\Release`. Se aparecer `CS2012`, rerodar de forma sequencial antes de entrar em paranoia.
- Probe com `dotnet ef migrations add` pode sujar `ApplicationDbContextModelSnapshot.cs`. Se foi só investigação, restaurar o arquivo antes de commitar.
- Hotfix que só “faz subir” pode ser válido em incidente, mas deve ser tratado como ponte, não como reconciliação definitiva de migration.

## Saída esperada

Ao terminar uma tarefa de backend persistido, deixar claro:

- quais arquivos estruturais mudaram
- se há migration real ou não
- se o startup foi considerado
- quais testes/builds passaram
- qual risco residual ficou
