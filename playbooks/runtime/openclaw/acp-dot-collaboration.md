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

O problema é somente de escopo no primeiro handshake: a CLI não expõe uma
opção para pedir permissões menores e o cliente do Gateway assume
`operator.admin` quando nenhum escopo é passado.

## Patch mínimo do cliente Dot

[`patches/acp-scoped-device-auth-2026.7.1.patch`](./patches/acp-scoped-device-auth-2026.7.1.patch)
adiciona `--scopes <lista>` ao subcomando `openclaw acp` e encaminha a lista
ao `GatewayClient`. A lista é normalizada contra os escopos conhecidos pelo
Gateway; valores desconhecidos ou vazios falham antes de conectar.

O patch é estritamente do cliente. Ele não altera o Gateway, regras de
pareamento, portas, credenciais nem o comportamento de clientes que não usam
`--scopes`.

Para o Dot, a única lista aceita no comando operacional é:

```text
operator.read,operator.write
```

Ela permite receber contexto e enviar trabalho ao agente. Não concede
`operator.admin`, `operator.pairing`, `operator.approvals` nem
`operator.talk.secrets`.

## Sessão de colaboração

Usar a chave estável `agent:main:sharebook-collab`. Ela é o espaço de contexto
da parceria, não a conversa particular do Raffa no Telegram.

Para tarefas paralelas, abrir sessões-filhas por tarefa e usar branch/worktree
e PR próprios. A sessão principal contém decisão, estado e handoff. Dois
clientes na mesma chave têm roteamento de eventos e cancelamento apenas
best-effort nesta versão; por isso, uma tarefa ativa deve ter um dono explícito
até o handoff.

## Pareamento e revogação

1. O Dot inicia o cliente patchado apontando ao WSS já existente, com
   `--scopes operator.read,operator.write` e a chave de sessão acima.
2. O Gateway cria um pedido de pareamento mostrando a identidade/fingerprint e
   os dois escopos solicitados.
3. Raffa aprova esse pedido concreto uma vez, depois de conferir os campos.
4. O token fica apenas no estado privado do Dot. Remover, revogar ou rotacionar
   esse dispositivo no Gateway encerra o acesso sem afetar outros clientes.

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

- O patch aplica limpo sobre o checkout `0790d9f5` da versão instalada.
- Os testes focados `acp-cli.option-collisions` e `acp/server.startup` foram
  executados com o patch e concluíram sem falha.
- O fonte temporariamente modificado para o teste foi revertido; nenhum
  container, configuração ou serviço foi alterado.
