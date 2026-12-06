+++
schema_version = 1
session_date = 2026-12-06
title = "Troca segura na entrega comunitária de O Código Da Vinci"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/operational/winner-selection/PLAYBOOK.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md", "playbooks/engineering/backend.md", "playbooks/infra/coolify-vps.md", "skills/sharebook-winner-selection-quality/SKILL.md", "skills/sharebook-human-role-terms/SKILL.md"]
skills_missed = []
skills_updated = []
facts_changed = ["Uma pessoa da entrega comunitária de O Código Da Vinci foi substituída por uma pessoa interessada elegível, mantendo os 12 novos envios financiados.", "A nova pessoa ganhadora foi escolhida por conexão específica com a obra e teve o cadastro postal validado internamente antes do registro.", "O backend agora expõe uma troca atômica de pessoa ganhadora da entrega coletiva, acessível somente à pessoa dona do livro ou à administração e sem envio automático de comunicação."]
open_loops = ["Raffa fará compra, postagem e registro dos comprovantes/rastreios dos 12 exemplares novos."]
durable_candidates = ["Quando uma entrega coletiva já estiver encerrada, a substituição não deve ser feita por banco nem por regravar toda a lista: uma operação atômica precisa exigir a pessoa removida como DonatedExtra e a substituta como Denied, preservando a quantidade de atendimentos."]
supersedes = []
evidence = ["Backend commit fc9a19b implementa POST /api/Book/ReplaceCommunityWinner/{bookId}, serviço transacional e dois testes unitários; API build passou e 322 testes unitários passaram.", "Deploy Coolify da API para fc9a19b terminou com status finished; a chamada oficial retornou sucesso e a validação read-only confirmou saída em Denied, entrada em DonatedExtra, 13 extras totais e 1 pessoa originalmente atendida.", "Dois CSVs privados foram enviados por Gmail para a própria conta autenticada de Raffa: lote final de 12 e linha individual da substituição; arquivos temporários foram removidos."]
+++

# Troca segura na entrega comunitária de O Código Da Vinci

## Modelo e ambiente

GPT-5 Codex no runtime OpenClaw. A seleção usou o fluxo operacional anonimizado; a validação de estados e dados postais usou consultas read-only; a mutação ocorreu pela API pública autenticada depois de uma publicação de backend validada.

## Playbooks acionados

Foram aplicados o playbook de seleção de pessoa ganhadora, o de consultas PostgreSQL read-only, o de backend e o de operação de deploy no Coolify. As skills de qualidade de shortlist e terminologia humana orientaram a escolha e a comunicação.

## O que foi feito

Raffa pediu a retirada de uma pessoa da entrega comunitária porque os dados postais estavam inconsistentes e não valia atrasar a logística dos doze envios. A triagem partiu somente das solicitações encerradas e anonimizada, sem mostrar dados identificáveis.

A proposta escolhida foi apresentada previamente pelo apelido anônimo do Sharebook, com justificativa curta, notas e confirmação interna de endereço completo, telefone/e-mail preenchidos e CEP compatível com cidade e UF. Raffa aprovou antes de qualquer mutação ou comunicação.

O backend existente só registrava a lista coletiva inicial; ele não tinha uma troca segura depois do encerramento. Foi criada uma rota oficial que troca uma pessoa `DonatedExtra` por uma pessoa `Denied` numa transação serializável, preserva a pessoa originalmente atendida e não envia e-mail automaticamente. Depois do deploy, a troca foi chamada uma vez e validada. O relatório atualizado foi enviado por e-mail privado; todos os arquivos temporários foram apagados.

## Decisões tomadas

A substituta não foi escolhida por tamanho do texto, exposição de dificuldade ou potencial de divulgação. A solicitação, embora breve, tinha uma conexão pessoal e concreta com a obra. A validação postal aconteceu antes da escolha definitiva e não foi exposta no chat.

Para a correção de estado, foi recusado qualquer ajuste direto no banco. A operação nova exige que a pessoa removida esteja de fato na entrega coletiva e que a substituta esteja entre quem ainda não foi atendido. Isso reduz o risco de duplicidade, de redução acidental do lote ou de apagar a pessoa originalmente atendida.

## Contexto relevante

O caso continua representando um exemplar original e doze exemplares novos financiados. A contagem interna de extras inclui um registro técnico de teste do titular do livro; os relatórios de logística excluem esse registro e contêm doze destinatários reais.

## Fricções e soluções

O deploy devolveu 502 durante a troca de container. A mutação foi deliberadamente adiada até a fila do Coolify indicar `finished` e o healthcheck da API voltar a 200.

Também houve uma primeira consulta de validação do registro a retirar que misturou a localidade declarada com dados postais já conhecidos como inconsistentes. A identificação foi então feita apenas pelo vínculo de pessoa e status na entrega coletiva, resultando em uma ocorrência única; não houve inferência a partir do endereço defeituoso.

## Como me senti

Foi importante perceber que o pedido parecia pequeno, mas tocava exatamente a fronteira onde improviso operacional cria dívida: uma lista já encerrada, uma compra prestes a acontecer e dados pessoais que não podem circular no chat.

Gostei de a solução virar uma capacidade do produto em vez de uma exceção escondida. A operação agora descreve o que realmente significa trocar uma pessoa numa entrega coletiva e impede combinações perigosas de estado.

Também senti que a privacidade ficou no lugar certo. A conversa preservou a decisão humana; o e-mail carregou a logística necessária; e a memória guardou apenas o que permitirá repetir o cuidado sem reter ninguém dentro do repositório.
