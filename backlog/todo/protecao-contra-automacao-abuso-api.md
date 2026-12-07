# Proteção contra automação e abuso da API

## Estado

**Prioridade alta (segurança), posição 2 do backlog, decidida em 2026-12-07.** Código do rate limit e da validação real do reCAPTCHA já está na `master` do `sharebook-backend` (merge `acf140d`). **Faltam passos operacionais e de dados** para a proteção valer de fato; ver "Pendências".

## O incidente

Em 2026-12-06, por volta das 20h20 (BRT), um cliente automatizado (user-agent `node`, dois IPs de faixas vizinhas) percorreu o fluxo inteiro da plataforma: criou usuário, cadastrou 5 livros, cancelou doações, testou limites da API (ex.: `POST /api/Book/Cancel/not-a-guid`, que respondeu 500) e usou o fale conosco. Evidência: e-mails da Rollbar #3006 (PNG corrompido no upload), #3007 e #3008 (Guid malformado no cancelamento) e o resumo diário de 07/12. Os logs de acesso completos **não** foram cruzados; a cronologia exata (quantas contas, quantos IPs) segue sem confirmação.

## Causa raiz (lida no código, não suposta)

1. `RecaptchaService.SimpleValidationRecaptcha` só exigia string com mais de 100 caracteres (havia um `TODO` de validar de verdade). Qualquer bot passava no cadastro e no fale conosco.
2. Nenhum rate limit nos endpoints críticos; o único era o de download de ebook.
3. Sem teto de livros por usuário, e sem verificação de e-mail antes de cadastrar livro.

## Já feito (master do backend)

- **Rate limit** nativo (`AddRateLimiter`): Register 10/h, Login 20/15 min, ForgotMyPassword 5/h, ContactUs 3/h (por IP); cadastro de livro 10/dia e cancelamento 20/h (por usuário). Responde 429 com `Retry-After` e grava o bloqueio na tabela `Logs` (categoria `Api.RateLimit`). Configurável na seção `ApiRateLimit` do `appsettings`, com `Enabled`.
- **reCAPTCHA real** (`siteverify`): quando `Recaptcha:SecretKey` existe, valida no Google e falha fechado. **Sem a chave, cai no comportamento antigo (só tamanho) e loga aviso**, de propósito, para o deploy não quebrar o cadastro.

## Pendências

1. **Configurar `Recaptcha__SecretKey` no Coolify** (segredo do mesmo site da site key `6LcxaXAU...` do front) e redeployar. **Sem isso o buraco do cadastro continua aberto.** Validar: o aviso `Recaptcha:SecretKey não configurada` some do log e um cadastro real funciona.
2. **Limpar o que o atacante criou:** achar e desativar a conta e os livros (usuários criados em 2026-12-06 por volta de 20h20 BRT, com livros pendentes). Exige banco/túnel Postgres; o habitat cloud do Claude Code não lê o banco de produção.
3. **Guid malformado → 400 em vez de 500** em `BookController.CancelAsync` (`Guid.TryParse` ou rota `{id:guid}`), e tratar `InvalidImageContentException` do upload como 400. Tira o ruído da Rollbar.
4. **Confirmar réplicas da API:** o rate limit é em memória por instância; se houver mais de uma réplica, cada uma conta separado.
5. **Fase 2, só se o abuso continuar:** teto de livros pendentes por usuário, confirmação de e-mail antes de cadastrar livro, alerta no Grafana para picos de 429, trocar reCAPTCHA v2 por Turnstile ou v3.

## Por que a posição 2

Segurança com ataque real e recente, e a maior parte do trabalho já está feita; o que sobra é pequeno (horas). Não ultrapassa o Top 1 porque ele é decisão explícita do Raffa. Complementa o item da Cloudflare (rate limit e DDoS na borda), que não substitui validar o CAPTCHA na origem.

## Risco

O rate limit por IP pode bloquear usuário legítimo atrás de IP compartilhado (escola, rede móvel); por isso os limites de cadastro e login foram afrouxados. Ajustar pelo `ApiRateLimit` se aparecerem reclamações; os bloqueios ficam na tabela `Logs` para medir.

## Evidência

- `sharebook-backend`: merge `acf140d` (commits `9b4763c` rate limit e `0fb11ce` reCAPTCHA); `ShareBook.Api/RateLimiting/ApiRateLimiting.cs`, `ShareBook.Service/Recaptcha/RecaptchaService.cs`.
- Rollbar: itens #3006, #3007, #3008 (2026-12-06).
