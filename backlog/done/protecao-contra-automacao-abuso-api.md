# Épico — Segurança da aplicação: automação, autorização e sessão

## Estado

**Concluído em 2026-12-10.** Este épico substituiu o recorte estreito de “proteção contra automação” decidido em 2026-12-07. O incidente de 2026-12-06 revelou abuso por bot; a auditoria estática de 2026-12-08 confirmou também falhas de autorização, tratamento de erro e sessão.

O rate limit e a validação real de reCAPTCHA já estão na `master` do `sharebook-backend` (merge `acf140d`). **Todo o P0 foi concluído em 2026-12-08:** o segredo do reCAPTCHA foi configurado com segurança em produção, o histórico de visitas passou a aceitar somente o próprio perfil, os erros passaram a ser seguros e os rastros confirmados do incidente foram removidos. P1.0 e P1.2 também foram concluídos; os demais recortes foram cancelados no fechamento do épico.

## Objetivo

Reduzir de forma mensurável quatro riscos: criação e abuso automatizados, acesso indevido a dados de outra pessoa, comprometimento de contas privilegiadas e vazamento de detalhes internos da aplicação.

Não é um convite para acrescentar atrito indiscriminado. A proteção deve atingir ações sensíveis, preservar o fluxo normal de leitores e gerar evidência operacional de que está funcionando.

## Contexto e evidência

Em 2026-12-06, entre 20h01 e 20h31 (BRT), um cliente automatizado percorreu o fluxo inteiro: criou 22 contas, cadastrou cinco livros, criou solicitações em livros existentes, sondou a API com entradas inválidas e usou o Fale Conosco. O escopo persistido foi correlacionado e removido no P0.4; identidade da origem, IPs e eventual entrega de mensagens externas não são registrados aqui.

Achados confirmados na auditoria estática de 2026-12-08:

- se `Recaptcha__SecretKey` não estiver configurada, a aplicação volta à validação legada de formato/tamanho do token;
- uma pessoa autenticada pode consultar o histórico de visitas de outro perfil, em vez de apenas o próprio;
- exceções não tratadas podem devolver detalhes internos ao cliente;
- os novos limites vivem na memória de cada instância; múltiplas réplicas e reinícios reduzem sua eficácia;
- login e recuperação de senha revelam se um e-mail existe;
- executor de jobs e webhook de bounce compartilham uma credencial estática;
- JWT é bearer, fica no `localStorage`, dura 24 horas e não tem revogação/versionamento individual.

Há itens de endurecimento adicionais (CORS amplo, Swagger/Ping informativos expostos, senha mínima curta, custo do hash e fallbacks de segredos de desenvolvimento). Eles entram nas fases posteriores; não devem competir com o bloqueio dos riscos ativos.

## Ordem de execução

### P0 — Conter, tornar a proteção real e fechar exposição direta

#### P0.1 — Ativar reCAPTCHA real em produção — concluído em 2026-12-08

1. `Recaptcha__SecretKey` configurada no Coolify pelo model criptografado da própria plataforma, sem valor em repositório, log ou memória.
2. Restart controlado da API concluído; container voltou `healthy` e o endpoint público de saúde respondeu `200`.
3. O aviso de segredo ausente desapareceu. O `siteverify` respondeu `invalid-input-response` para token controlado inválido, e o endpoint público do Sharebook recusou o mesmo token sem executar a ação subsequente.

**Resultado:** o backend consulta `siteverify`, falha fechado para token inválido e não exibe mais o fallback legado. A prova de cadastro humano permanece coberta pelo fluxo público normal; não foi criado usuário de teste.

#### P0.2 — Corrigir autorização do histórico de visitas — concluído em 2026-12-08

1. `GET /api/Account/WhoAccessed/{userId}` compara o ID da rota com a sessão autenticada e devolve `403 Forbidden` quando divergem. Não foi criado bypass administrativo: não há necessidade operacional comprovada para alguém ler o histórico de outro perfil.
2. Teste de integração cobre os dois contratos: pessoa A recebe `403` ao consultar B; a própria pessoa recebe `200`.
3. A revisão pontual das rotas autenticadas com ID não confirmou outro acesso cruzado a dados de pessoa usuária: endpoints operacionais relevantes estão atrás de permissão administrativa e o CRUD genérico restante atende somente categorias, sem dado pessoal.

**Validação:** 32 testes de integração passaram. O deploy `914bd53` foi concluído; o container ficou `healthy` em produção e a rota mantém a fronteira autenticada (`401` sem token).

#### P0.3 — Não vazar detalhes internos em erros — concluído em 2026-12-08

1. Middleware global agora devolve mensagem genérica e `X-Correlation-ID`/`correlationId` em falhas inesperadas; o detalhe da exceção fica somente no log/Rollbar.
2. `FormatException` de entrada (incluindo GUID malformado) devolve `400`; capa inválida ou corrompida é recusada com `400` antes de qualquer persistência, tanto no cadastro quanto na atualização de livro.
3. Testes de integração cobrem GUID e imagem inválidos; teste unitário garante que o `500` não contém tipo ou mensagem interna e traz a correlação.

**Validação:** 327 testes unitários e 34 de integração passaram; build Release da API passou sem erros. O deploy `ff7e27a` concluiu, o container ficou `healthy`, `/health` respondeu `200` e `GET /api/Book/not-a-guid` autenticado respondeu `400` com mensagem segura. Persistem avisos preexistentes de dependência/nulabilidade, fora deste recorte.

#### P0.4 — Responder ao incidente e preservar evidência — concluído em 2026-12-08

1. Logs de requisição e auditoria do banco correlacionaram duas rajadas do mesmo cliente automatizado entre 20h01 e 20h31 (BRT): 22 contas, cinco livros físicos (quatro cancelados e um aguardando aprovação) e cinco solicitações em livros de outras pessoas. Das solicitações, quatro já estavam canceladas; uma ainda estava ativa.
2. Limpeza transacional em produção, com contagens prévias obrigatórias, removeu as 22 contas, 22 endereços, 21 jornadas/entregas de onboarding, os cinco livros, as cinco solicitações e as capas/miniaturas que ainda existiam. Nenhum livro de outra pessoa foi removido. Os nove eventos de auditoria dos livros foram preservados como evidência.
3. A verificação posterior encontrou zero contas, livros ou solicitações do escopo confirmado; API e container permaneceram saudáveis. Não foi possível atribuir o cliente a uma pessoa física, nem afirmar se e-mails ou a mensagem de Fale Conosco já tinham sido entregues externamente; esses efeitos não são reversíveis pelo banco.

**Resultado:** não restam objetos abusivos ativos no escopo confirmado, e a linha do tempo fica registrada sem IPs, e-mails, IDs ou outro dado pessoal.

### P1 — Fazer os controles resistentes a escala e abuso distribuído

#### P1.0 — CAPTCHA orientado a risco — concluído em 2026-12-08

1. Recuperação de senha agora exige CAPTCHA válido antes de disparar e-mail, além do limite por IP já existente.
2. Denúncia pública de direitos autorais exige CAPTCHA válido e ganhou limite próprio de 3 tentativas por IP/hora.
3. Login pede CAPTCHA somente após três falhas no mesmo identificador em 15 minutos; o frontend antecipa o checkbox após duas falhas para evitar uma quarta tentativa frustrada. Sucesso limpa o desafio.
4. O primeiro cadastro de livro de uma pessoa não administrativa exige CAPTCHA, validado também no backend; a tela só o exibe quando a API confirma que é necessário.

**Limite conhecido:** o estado do desafio adaptativo de login vive na memória da instância atual. Isso é suficiente com a única réplica atual; se a topologia passar a ter mais de uma, reabrir P1.1 para movê-lo junto com os demais limites a armazenamento distribuído.

#### P1.1 — Rate limit consistente entre instâncias — cancelado em 2026-12-08

A produção tem uma única instância da API no Coolify. Logo, o estado atual em memória não sofre divisão entre réplicas e Redis acrescentaria custo/complexidade sem fechar um risco presente. Os limites por usuário/IP e as respostas `429` continuam válidos na instância única.

**Reabrir somente se:** a API passar a rodar com mais de uma réplica, ou se o estado do limitador for movido para processo externo por outra razão operacional.

#### P1.2 — Fechar enumeração e abuso de identidade — concluído em 2026-12-08

1. Login agora devolve o mesmo `404` e a mesma mensagem genérica para e-mail inexistente, senha incorreta, entrada de credencial inválida e bloqueio temporário. CAPTCHA adaptativo continua valendo por tentativa, sem expor a existência da conta.
2. Recuperação de senha, após CAPTCHA válido, sempre devolve `200` com a mesma confirmação — haja ou não conta. Além do limite existente de 5 pedidos/IP/hora, há limite de 3 pedidos/e-mail/hora. A chave de memória é o SHA-256 do e-mail normalizado; endereço e hash não são registrados em log. O primeiro bloqueio da janela gera o evento operacional `PasswordRecoveryEmailBlocked` sem dado pessoal.
3. Confirmação de e-mail para novos cadastros: o cadastro não cria sessão autenticada. Assim, qualquer fluxo novo que já exija autenticação nasce protegido sem depender de cada controller lembrar de `EmailConfirmed`. A jornada compartilhada aparece desde o primeiro campo e deixa a sequência visível: **1. Conta → 2. E-mail → 3. Começar**; a etapa ativa fica azul, as concluídas ficam verdes e os passos são ligados por uma trilha que cabe no celular. Na etapa 2, a pessoa decide quando disparar o e-mail pelo botão “Enviar código por e-mail”; o campo para seis dígitos já está visível, mas só é liberado e recebe foco depois desse clique. O código é único e válido por 10 minutos. O cadastro não dispara o código automaticamente. A mesma tela aparece após uma tentativa de login com credenciais corretas de conta pendente, com texto específico de retorno. O envio é público porque a pessoa ainda não pode entrar; responde de forma neutra para conta existente, inexistente ou já confirmada e tem limite de 3/h por IP e por SHA-256 do e-mail normalizado, sem reter endereço ou hash em log. A confirmação também tem limite por IP e por identificador hasheado, para impedir tentativa massiva de adivinhação. Contas existentes foram preservadas como confirmadas pela migration, sem bloqueio retroativo. Para menores, a aprovação do responsável continua como regra adicional.

**Validação:** testes de integração com conta existente e inexistente provaram respostas externas idênticas em login, recuperação e envio de confirmação; os testes também cobrem normalização, limite por identificador, expiração da janela e consumo único do código. A versão final centralizada passou com `330` testes unitários, `41` de integração, build Release, `220` testes do frontend e build de produção. Deploys `2610d49` (API) e `a9fd6e5` (frontend) terminaram `healthy`; `/health` respondeu `200`, a API devolveu `400` seguro para token inválido e a rota pública de confirmação respondeu `200` pelo frontend novo. Um ajuste posterior do frontend corrige a apresentação desse bloqueio: o interceptor devolvia a mensagem como lista e os formulários caíam no erro genérico. Cadastro e solicitação agora mostram a orientação de confirmação e oferecem reenvio no próprio contexto; teste do formulário cobre o formato real de erro interceptado. A correção (`b290054`) passou com `218` testes do frontend e build de produção; o deploy terminou `healthy`, a home respondeu `200` e uma rota inexistente continuou respondendo `404` SSR real. A centralização foi publicada nos commits `990e3b2` (API) e `c73ba0f` (frontend): os dois containers ficaram `healthy`, `/health` respondeu `200`, a rota `/confirmar-email` renderizou os três passos pelo SSR e uma rota inexistente continuou em `404` real. A evolução para código explícito passou novamente `330` testes unitários, `41` de integração, `220` testes do frontend e builds Release/produção. Os deploys `a02366b` (API) e `dddc22b` (frontend) terminaram `healthy`; `/health` respondeu `200`, o envio neutro de código retornou `200`, um código inválido retornou `400`, a tela pública renderizou “Enviar código por e-mail” e a rota inexistente preservou `404` SSR real. O refinamento de jornada (`0333cd0` + `e360d18`) passou com `225` testes do frontend e build de produção: a imagem `e360d185…` ficou healthy, `/register` devolveu `200` com “Etapa 1 de 3” no SSR e a rota inexistente continuou em `404` real. A revisão visual móvel confirmou a trilha e o formulário sem overflow.

**Resultado:** não há oráculo de existência pelo contrato dos fluxos públicos, e um atacante que distribui IPs ainda encontra o limite por e-mail antes de poder disparar mais recuperações.

#### P1.3 — Isolar superfícies operacionais — cancelado em 2026-12-10

Cancelado por decisão do Raffa. Não houve vazamento nem incidente atribuível a essas superfícies; o benefício do endurecimento proposto não justifica tratá-lo como prioridade P1.

- Swagger permanece público: o projeto é open source, portanto ocultá-lo não protege a superfície real.
- O executor de jobs continua no desenho atual, autenticado por token, sem migração para cron/rede interna motivada por evidência.
- A separação da credencial do executor e do webhook de bounce, e a falha fechada para configuração de segredo ausente, podem ser reavaliadas apenas quando houver uma mudança concreta de configuração ou evidência de risco. Não ficam como trabalho pendente deste épico.

### P2 — Proteger contas privilegiadas e sessões

#### P2.1 — MFA focado em risco, não universal — cancelado em 2026-12-10

1. Tornar MFA obrigatório para administradores, aprovadores, importer e qualquer papel com acesso operacional ou a dados de pessoas usuárias.
2. Preferir passkeys/WebAuthn; oferecer TOTP e códigos de recuperação como alternativa. Não usar SMS.
3. Exigir reautenticação/step-up para ações administrativas destrutivas e exportações sensíveis.

**Decisão:** não exigir 2FA de leitores e doadores nesta fase. Isso não bloqueia um bot que cria a própria conta e acrescentaria atrito onde o incidente não ocorreu.

**Cancelamento:** não há incidente ou evidência de risco atual que justifique introduzir MFA para os papéis privilegiados. Não fica pendente neste épico.

#### P2.2 — Revogação e ciclo de vida de sessão — cancelado em 2026-12-10

1. Reduzir o TTL de tokens privilegiados e introduzir revogação/versionamento de sessão para que perda de permissão, reset de senha ou logout administrativo invalidem tokens emitidos.
2. Manter rotação da chave de assinatura JWT como procedimento de emergência: ela invalida todos os tokens de uma vez e derruba também sessões legítimas.
3. Documentar e ensaiar o procedimento de resposta a comprometimento de conta admin.

**Cancelamento:** não há comprometimento conhecido de conta privilegiada nem necessidade operacional que justifique redesenhar o ciclo de sessão. A rotação global da chave JWT continua sendo o corte de emergência existente.

### P3 — Endurecimento estrutural — cancelado em 2026-12-10

1. Reduzir CORS aos domínios necessários; adotar CSP forte e plano de migração de token em `localStorage` para sessão mais resistente a XSS (cookies `HttpOnly`, `Secure`, `SameSite`, com CSRF tratado no desenho).
2. Aumentar a qualidade de senha, bloquear senhas vazadas e migrar gradualmente o custo do hash para parâmetro moderno, com rehash no login.
3. Adicionar alertas para picos de 429, falhas de CAPTCHA, resets e ações administrativas; revisar periodicamente rotas autenticadas para IDOR.
4. Reavaliar Turnstile/reCAPTCHA v3 e reputação de conta somente se a telemetria mostrar que os controles atuais não bastaram.

**Cancelamento:** itens de endurecimento sem incidente ou evidência concreta não ficam como escopo aberto deste épico. Podem ser rediscutidos apenas se um sinal operacional justificar um item novo e específico.

## Fora de escopo deste épico

- Cloudflare/CDN/DDoS permanece no item próprio: é defesa de borda e não substitui autorização, CAPTCHA ou rate limit na origem.
- Não criar 2FA obrigatório para todo o público sem evidência de risco que o justifique.
- Não registrar segredos, IPs, e-mails, IDs de conta ou outros dados pessoais neste backlog público.

## Fechamento do épico

Concluídos: P0, P1.0 e P1.2 — os riscos confirmados pelo incidente e pela auditoria foram tratados e validados em produção. Cancelados por decisão do Raffa: P1.1, P1.3, P2 e P3 — não há evidência de risco atual que justifique mantê-los como trabalho pendente. Novos sinais devem originar itens específicos, com escopo, valor e validação próprios.

## Referências

- `sharebook-backend` merge `acf140d`: rate limit e reCAPTCHA.
- Rollbar: ocorrências do incidente de 2026-12-06 (consultar ambiente autorizado; não copiar dados para este repositório).
- Auditoria estática de segurança de 2026-12-08.
