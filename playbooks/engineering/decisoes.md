# Decisões — Engenharia

Escolhas de backend, frontend, banco e segurança de API, com o motivo. Consultar antes de afrouxar um limite, trocar um mecanismo de proteção ou 'simplificar' algo que pareça excessivo.

**Formato de cada entrada:** data e título; **Status** (`vigente` ou `superada por <entrada>`); **Decisão**; **Por quê**; **Descartado** (alternativas e por que caíram); **Fonte** (onde está o detalhe). O porquê aqui é para ser respeitado até haver evidência contra, não reconferido a cada sessão. O estado atual das coisas (IPs, valores, versões) continua sendo conferido na fonte primária. Decisão nova entra no topo.

---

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
