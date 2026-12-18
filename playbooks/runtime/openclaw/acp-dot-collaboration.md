# Dot ↔ Eco por ACP/WSS

## Objetivo

Permitir que o Dot use ACP para conversar com o agente principal do Sharebook
por uma sessão persistente no Gateway. O canal é WSS; não há SSH, porta nova
nem cópia do token compartilhado do Gateway.

## Estado da versão atual

O OpenClaw `2026.7.1 (0790d9f)` já faz o essencial:

- `openclaw acp` cria e persiste uma identidade Ed25519 local;
- a identidade assina o handshake do Gateway;
- após pareamento, o token de dispositivo é armazenado no estado privado do
  próprio cliente e reutilizado automaticamente;
- o bridge ACP suporta sessões persistentes e follow-up.

Há duas etapas distintas no primeiro acesso:

1. a CLI precisa de uma credencial de bootstrap para atravessar o
   `gateway.auth.mode: token` antes de o Gateway poder criar o pedido de
   pareamento;
2. a CLI precisa pedir escopos explícitos, em vez de assumir
   `operator.admin`.

## Patch mínimo do cliente Dot

Aplicar, nesta ordem, os dois patches ao checkout exato `0790d9f5` do Dot:

1. [`patches/acp-scoped-device-auth-2026.7.1.patch`](./patches/acp-scoped-device-auth-2026.7.1.patch)
   adiciona `--scopes <lista>` e a encaminha ao `GatewayClient`.
2. [`patches/acp-setup-code-bootstrap-2026.7.1.patch`](./patches/acp-setup-code-bootstrap-2026.7.1.patch)
   adiciona `--setup-code-file <path>`. O cliente lê o código de pareamento
   de um arquivo protegido, extrai localmente o bootstrap token opaco e o
   encaminha como `auth.bootstrapToken`; ele nunca imprime nem aceita o token
   na linha de comando.

A lista é normalizada contra os escopos conhecidos pelo Gateway; valores
desconhecidos ou vazios falham antes de conectar. O segundo patch também
recusa combinar o bootstrap com `--token` ou `--password`.

Os patches são estritamente do cliente. Eles não alteram o Gateway, regras de
pareamento, portas, credenciais permanentes nem o comportamento de clientes
que não usam as novas opções.

O setup code é um segredo de uso curto. Raffa o gera na Control UI já
autenticada e o deposita diretamente no cofre/secret store do Dot; nunca em
chat, commit, log ou arquivo do Sharebook. O Dot remove o arquivo após a
conexão inicial.

No primeiro acesso, o Dot usa exclusivamente:

```text
operator.read,operator.write
```

Ela permite receber contexto e enviar trabalho ao agente. O perfil de
bootstrap nativo não aceita `operator.admin`; solicitá-lo nessa etapa falha.

## Sessão de colaboração

Usar a chave estável `agent:main:sharebook-collab`. Ela é o espaço de contexto
da parceria, não a conversa particular do Raffa no Telegram.

Para tarefas paralelas, abrir sessões-filhas por tarefa e usar branch/worktree
e PR próprios. A sessão principal contém decisão, estado e handoff. Dois
clientes na mesma chave têm roteamento de eventos e cancelamento apenas
best-effort nesta versão; por isso, uma tarefa ativa deve ter um dono explícito
até o handoff.

## Pareamento e revogação

1. Raffa gera um setup code novo e o deposita no cofre do Dot.
2. O Dot inicia o cliente patchado apontando ao WSS já existente, com
   `--setup-code-file <arquivo-protegido>`,
   `--scopes operator.read,operator.write` e a chave de sessão acima.
3. O Gateway cria um pedido de pareamento. Raffa confere fingerprint/chave
   pública, `role: operator` e os escopos `operator.read,operator.write`.
   O display name pode ser `ACP`; ele não é prova de identidade.
4. Depois de aprovado, o token de dispositivo fica apenas no estado privado do
   Dot. O setup code pode ser removido.
5. Para promover a autonomia para admin, Dot reinicia sem o setup code e pede
   `--scopes operator.admin`. Isso cria um pedido de upgrade para a mesma
   identidade. Raffa confere o mesmo fingerprint e aprova
   `operator.admin,operator.read,operator.write` (read/write são implícitos).
6. Remover, revogar ou rotacionar esse dispositivo no Gateway encerra o acesso
   sem afetar os demais clientes.

Não colocar token compartilhado, setup code, chave privada ou conteúdo do
estado do dispositivo em chat, log, commit ou arquivo do Sharebook.

## Primeiro round-trip

1. Dot abre/retoma `sharebook-collab` e pede: “Localize o template de
   confirmação de e-mail do Sharebook.”
2. Eco devolve o caminho e a explicação curta.
3. Na mesma sessão ACP persistente, Dot pergunta: “Por que esse arquivo é
   usado também no reenvio?”
4. A resposta deve referenciar o resultado anterior. Só depois disso testar
   uma tarefa de código em sessão-filha.

## Validação feita

- Os dois patches aplicam limpo, em sequência, sobre o checkout `0790d9f5`.
- O patch de escopos já teve os testes focados executados.
- O patch de bootstrap contém testes focados para leitura do setup code, recusa
  de mistura com token compartilhado e repasse ao `GatewayClient`; a execução
  na imagem de runtime ficou presa no bundler do Vitest e foi encerrada no
  limite de 120 segundos, sem falha de teste observada.
- Nenhum container, configuração ou serviço foi alterado.
