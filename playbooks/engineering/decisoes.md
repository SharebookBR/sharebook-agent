# Decisões — Engenharia

Escolhas de backend, frontend, banco e segurança de API, com o motivo. Consultar antes de afrouxar um limite, trocar um mecanismo de proteção ou 'simplificar' algo que pareça excessivo.

**Formato de cada entrada:** data e título; **Status** (`vigente` ou `superada por <entrada>`); **Decisão**; **Por quê**; **Descartado** (alternativas e por que caíram); **Fonte** (onde está o detalhe). O porquê aqui é para ser respeitado até haver evidência contra, não reconferido a cada sessão. O estado atual das coisas (IPs, valores, versões) continua sendo conferido na fonte primária. Decisão nova entra no topo.

---

## 2026-12-19 — Um único Grafana Alloy no host para coleta local
- **Status:** vigente; coleta de Postgres e `pg_stat_statements` implantadas.
- **Decisão:** manter uma única instância de Grafana Alloy na VPS como coletor local de observabilidade. Ela coleta logs de containers quando essa é a fronteira adequada e, quando a coleta de banco for implantada, as métricas internas do Postgres. A API preserva logs e métricas estruturados por OTLP direto para o Grafana Cloud. O Grafana Cloud (Loki e Prometheus/Mimir) continua sendo a fonte de verdade histórica e de consulta; Alloy é o agente de coleta e envio local, não a fonte de dados.
- **Por quê:** a VPS é deliberadamente enxuta. Dois ou mais coletores repetiriam processos, imagens, volumes de posições, credenciais e manutenção sem acrescentar redundância útil. Ao mesmo tempo, forçar os logs estruturados da API a passarem por Alloy não poupa processo e exigiria serializar, reler e reconstruir `ClientIp`, `UserAgent` e demais campos. Cada caminho fica com a fronteira que o justifica: aplicação produz e envia sua própria telemetria; Alloy observa o host e o Postgres; Grafana Cloud conserva e consulta.
- **Descartado:** criar um Alloy exclusivo para o Postgres ou manter coletores paralelos por serviço; migrar os logs da API para Alloy apenas por padronização. Reabrir a última hipótese somente se houver benefício comprovado que compense a perda de simplicidade e o risco de paridade. A API não deve coletar métricas do banco.
- **Fonte:** `grafana-cloud-explorer.md` (contrato operacional), `../infra/arquitetura-sharebook.md` (topologia e orçamento da VPS) e a discussão de arquitetura de 2026-12-19.

## 2026-12-10 — Proteção contra automação: rate limit nativo e reCAPTCHA real
- **Status:** vigente. Backend na master (merge `acf140d`).
- **Decisão:** rate limit nativo do ASP.NET (`AddRateLimiter`, janela fixa) nos endpoints críticos, particionado por IP para anônimo e por usuário para autenticado. Limites padrão: cadastro 10 por hora, login 20 em 15 min, esqueci a senha 5 por hora, fale conosco 3 por hora (por IP); criar livro 10 por dia e cancelar 20 por hora (por usuário). Respostas 429 com `Retry-After`, e log em `Api.RateLimit`. Em paralelo, o `RecaptchaService` passou a validar no `siteverify` do Google.
- **Por quê:** em 2026-12-06 um bot criou usuário, cadastrou livros, cancelou doações e sondou a API. A causa raiz era o reCAPTCHA falso (só checava tamanho > 100) mais a ausência de rate limit. O rate limit nativo foi o quick win: sem dependência nova, sem mexer em infra.
- **Descartado:** limites mais apertados em cadastro e login: escola e rede móvel compartilham IP, então 10 por hora e 20 em 15 min foram deliberadamente frouxos.
- **Fail-open do reCAPTCHA:** sem `Recaptcha:SecretKey` a validação cai no comportamento antigo com aviso no log, porque ligar a validação sem a chave derrubaria o cadastro em produção. Com a chave, falha fechada (erro de rede, timeout ou JSON inválido rejeitam). O Raffa informou em 2026-12-10 que configurou `Recaptcha__SecretKey` no Coolify; a chave nunca vai para o repositório.
- **Fonte:** `sessions/2026-12-10-protecao-automacao-estol-e-porques.md`. O estado atual do programa (CAPTCHA adaptativo, limpeza do incidente, enumeração de identidade e o que falta) está em `backlog/todo/protecao-contra-automacao-abuso-api.md`.

## 2026-12-08 — Rate limit em memória, sem Redis (P1.1 cancelado)
- **Status:** vigente. Reabrir só se a condição abaixo mudar.
- **Decisão:** manter o estado do limitador (e o do CAPTCHA adaptativo de login) em memória da instância da API, sem armazenamento distribuído.
- **Por quê:** a produção roda uma única instância da API no Coolify, então o estado em memória não se divide entre réplicas. Redis acrescentaria custo e complexidade sem fechar nenhum risco presente.
- **Descartado:** Redis (ou outro armazenamento externo) para o limitador.
- **Condição de reabertura:** a API passar a rodar com mais de uma réplica, ou o estado do limitador ser movido para processo externo por outra razão operacional. Nesse caso o desafio adaptativo de login também precisa sair da memória.
- **Fonte:** `backlog/todo/protecao-contra-automacao-abuso-api.md` (P1.0 e P1.1).
