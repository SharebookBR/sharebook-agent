+++
schema_version = 1
session_date = 2026-12-05
title = "Go da Lista de Desejos e início da entrega do piloto"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["skills/sharebook-winner-selection-quality/SKILL.md", "skills/sharebook-human-role-terms/SKILL.md"]
skills_missed = []
skills_updated = []
facts_changed = ["Raffa confirmou o go da Lista de Desejos após conversar com Josué.", "A prioridade imediata é entregar os livros viabilizados pela Vakinha, a partir dos 122 pedidos históricos de O Código Da Vinci.", "Raffa informou preço atual de R$ 10 por exemplar e frete aproximado de R$ 20: o custo de referência é R$ 30 por entrega.", "Raffa decidiu viabilizar 12 cópias mesmo se precisar cobrir a diferença pessoalmente.", "A doação encerrada o-codigo-da-vinci_copy1 agora registra 13 pessoas ganhadoras: a pessoa original e 12 selecionadas pela campanha, sem criar 12 livros duplicados.", "A API e o frontend foram publicados em 2026-12-05 com atendimento plural privado: pessoa doadora/admin vê a lista; cada pessoa ganhadora vê somente o próprio registro; rastreio do exemplar original não é herdado pelas 12 novas pessoas."]
open_loops = ["Contactar as 12 pessoas recém-selecionadas, confirmar interesse e remover impedimentos de atendimento antes da compra/envio.", "Comprar e enviar as 12 cópias; só então concluir a entrega coletiva como recebida.", "Conciliar valor líquido e publicar prestação de contas agregada.", "Desenhar e testar o protótipo da Lista de Desejos v1; pagamento próprio permanece fora desta etapa."]
durable_candidates = ["A escolha de pessoas ganhadoras deve ser anônima e orientada pela ligação com a obra e qualidade do pedido; marketing jamais é critério de escolha.", "Entrevistas ou depoimentos só ocorrem depois da entrega, por convite voluntário e sem afetar o cuidado recebido."]
supersedes = ["sessions/2026-12-05-piloto-vaquinha-primeira-leitura.md: a pendência de decisão go/no-go foi resolvida com go."]
evidence = ["Declaração de Raffa no Telegram em 2026-12-05: 'Temos o go! Já falei com Josué.'", "Consulta operacional ao livro o-codigo-da-vinci_copy1: status Sent; 122 pedidos históricos (120 Denied, 1 Canceled, 1 Donated)."]
+++

# Go da Lista de Desejos e início da entrega do piloto

## Decisão

Raffa confirmou o go da Lista de Desejos após conversar com Josué. O go não autoriza iniciar checkout nem desenvolvimento sem o recorte de UX e escopo correspondente; neste momento, ele prioriza a entrega concreta do piloto Vakinha.

## Entrega dos livros

O financiamento será convertido em cópias de *O Código Da Vinci* para pedidos históricos. A triagem precisa ser justa: leitura anônima dos pedidos, qualidade mínima, conexão com a obra, impacto plausível e menor número de livros já recebidos apenas como desempate. Potencial para aparecer em campanha, rede social ou entrevista não participa da seleção.

Depois da escolha, qualquer convite para conversa ou depoimento é voluntário e independente da entrega. A prova de marketing deve nascer da prestação de contas, da compra e do envio bem executados.

## Entrega coletiva sem duplicar livros

O livro histórico `o-codigo-da-vinci_copy1` está em estado `Sent`. Dos 122 pedidos registrados, havia 120 recusados, 1 cancelado e 1 já atendido. Raffa recusou corretamente a alternativa de cadastrar doze livros iguais. O domínio já permitia vários vínculos `Donated`; o que faltava era o produto tratá-los com honestidade e privacidade.

Foram publicados o backend `8754e99` e o frontend `62582ad`. A operação coletiva muda, numa única transação, as doze solicitações escolhidas de `Denied` para `Donated`, mantém o status do livro e a pessoa ganhadora original intactos e grava a nota da Vakinha. O resultado confirmado é: 13 `Donated`, 108 `Denied` e 1 `Canceled`.

As pessoas selecionadas foram: Interessado 97, 37, 72, 86, 103, 16, 44, 82, 33, 109, 114 e 81. A seleção considerou somente a qualidade e a conexão dos pedidos, com livros previamente recebidos apenas como desempate; não usou potencial de marketing.

Na tela de atendimento, a pessoa doadora/admin pode gerir todas as 13 pessoas ganhadoras, com seus dados privados. Cada pessoa ganhadora recebe apenas o próprio registro. Quando há múltiplas pessoas ganhadoras, o rastreio do exemplar original, cancelamento e ações singulares ficam ocultos para não induzir atendimento errado.

## Próximos passos

1. Contactar as doze pessoas da campanha, confirmar interesse atual e remover impedimentos de atendimento.
2. Comprar e enviar as cópias; somente após a entrega real concluir o estado coletivo como recebido.
3. Publicar prestação de contas agregada; só então convidar voluntariamente algumas pessoas para compartilharem a experiência.
4. Em paralelo, discutir e prototipar a Lista de Desejos v1 conectiva.
