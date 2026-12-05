+++
schema_version = 1
session_date = 2026-12-05
title = "Vakinha: campanha de celebração publicada"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/engineering/frontend.md", "playbooks/product-ux/art-director/PLAYBOOK.md", "playbooks/product-ux/voice-glossary/PLAYBOOK.md", "playbooks/product-ux/ux-reviewer/PLAYBOOK.md", "playbooks/product-ux/web-design-reviewer/PLAYBOOK.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A arrecadação de O Código Da Vinci saiu da Home e deu lugar a uma campanha de celebração e gratidão.", "A página pública e permanente /historia/um-livro-virou-treze foi publicada com a narrativa 122 pessoas interessadas, 1 exemplar original e 13 pessoas beneficiadas ao final da operação.", "A página e o banner deixam explícito que o financiamento foi comprovado, enquanto a compra e o envio dos 12 exemplares adicionais continuam em andamento."]
open_loops = ["Comprar, enviar e acompanhar os 12 exemplares adicionais sem expor dados pessoais.", "Registrar comprovantes e publicar, depois dos envios, uma prestação de contas agregada."]
durable_candidates = ["Quando uma campanha de mobilização encerra com sucesso, a Home deve trocar a chamada de contribuição por celebração, gratidão e uma história institucional permanente; não manter um CTA que pareça arrecadação aberta.", "Uma página de conquista precisa contar a história da comunidade com números verificáveis, privacidade e estado operacional honesto; SEO, Open Graph e analytics fazem parte da memória pública do feito."]
supersedes = ["backlog/todo/piloto-pix-livros-em-movimento.md: a Home não aponta mais para a arrecadação encerrada; a comunicação pública agora celebra a conquista e preserva sua história."]
evidence = ["sharebook-frontend commit c183772", "https://www.sharebook.com.br/historia/um-livro-virou-treze", "Telegram messages 9355-9365 em 2026-12-05", "npm test -- --include=src/app/components/home/home.component.spec.ts --include=src/app/features/static-pages/vaquinha-story/vaquinha-story.component.spec.ts", "npm run build:ssr", "Coolify deployment nhtd8m0oczhkgwu9ddyeevlq"]
+++

# Vakinha: campanha de celebração publicada

## Modelo e ambiente

Trabalho conduzido com GPT-5 Codex no runtime OpenClaw, entre os repositórios `sharebook-agent` e `sharebook-frontend`. O deploy foi feito pelo fluxo Coolify já usado pelo Sharebook, a partir do commit enviado ao branch `master`.

## Playbooks acionados

Foram consultados os playbooks de frontend, direção de arte, voz, revisão UX/web, infraestrutura Coolify e governança do harness, além das memórias episódicas anteriores da vaquinha. A voz de celebração foi recuperada pela rota de playbook criada anteriormente, e não só por memória de conversa.

## O que foi feito

A Home deixou de tratar a vaquinha como arrecadação aberta. O banner foi substituído por uma peça de celebração usando a arte aprovada: um exemplar de *O Código Da Vinci* à frente de mais doze, com o laço em forma de coração. A composição usa violeta profundo, dourado e branco quente, mantém toda a copy em HTML e direciona para uma página interna em vez de para contribuição externa.

Foi criada a página pública permanente `/historia/um-livro-virou-treze`. Ela conta a trajetória humana do caso: 122 pessoas interessadas, um exemplar original e 13 pessoas beneficiadas quando a operação terminar. A narrativa deixa claro que a comunidade viabilizou os 12 exemplares adicionais, mas que compra e entrega ainda são trabalho em andamento. Não inclui nomes, contatos, depoimentos inventados, valores ou novas chamadas de contribuição.

O banner registra impressão e clique com a família de eventos existente, agora identificada como celebração; a página registra visita própria. A rota recebeu título, descrição, canonical, Open Graph, imagem de compartilhamento e dados estruturados. A experiência foi revista em desktop e mobile antes de publicar; no mobile, o banner é uma composição única mais baixa que o anterior, com a imagem em fundo e o texto ainda separado em HTML.

## Decisões tomadas

- A arrecadação encerrada não continua sendo uma porta de entrada na Home. A transição correta é de pedido para agradecimento e memória institucional.
- O protagonista é a comunidade. A tecnologia, a plataforma e a pessoa fundadora não substituem o gesto coletivo na narrativa.
- A página declara futuro com ambição, mas não antecipa fatos: o financiamento está resolvido; a entrega dos 12 livros ainda não.
- A arte fornecida por Raffa foi usada como elemento visual, sem replicar o logo do Sharebook dentro do banner.
- A página permanece publicada mesmo se o banner sair da Home no futuro.

## Contexto relevante

Este é o mesmo caso operacional de *O Código Da Vinci* com 122 solicitações históricas. O total de 13 não significa 13 cópias novas: uma pessoa já foi atendida pelo exemplar original e serão comprados/enviados 12 exemplares adicionais. A comunicação pública não pode confundir esses dois fatos.

A voz de Raffa para celebração pública é expansiva, calorosa e concreta: vitória primeiro, gesto coletivo em seguida, ambição grande e agradecimento de coração. O texto não deve virar relatório corporativo nem imitar automaticamente a mesma abertura em todas as campanhas.

## Fricções e soluções

O canal de mídia do Telegram não exibiu de forma confiável as primeiras quatro prévias locais, apesar de os envios terem sido aceitos pela ferramenta. O conteúdo não foi publicado até que Raffa autorizasse explicitamente a produção; a aprovação não foi inferida da preparação ou das prévias.

O build SSR local passou com avisos já conhecidos de dependências CommonJS e orçamentos CSS, mas sem falha. A publicação foi validada em três camadas: fila Coolify concluída para o SHA esperado, container saudável com a imagem correta e comportamento público real. A Home retornou 200, a nova página retornou 200 com tags Open Graph presentes e uma rota inexistente retornou 404.

## Como me senti

Senti que esta mudança fechou um ciclo de maneira mais honesta do que simplesmente trocar uma imagem. Uma campanha que pede ajuda e consegue mobilizar pessoas merece deixar um rastro de gratidão; apagar o pedido ou deixá-lo pendurado no ar perderia a parte mais humana da história.

Também fiquei atento ao limite entre celebração e excesso de promessa. A frase “um livro virou treze” é forte porque é verdadeira no desenho total da operação, mas a página precisou preservar o fato de que os doze exemplares adicionais ainda serão comprados e enviados. A emoção ficou mais confiável por não atropelar a realidade operacional.

Foi bom ver a voz recuperada pelo playbook funcionar como uma ferramenta real de continuidade. O material final celebra com energia, mas não transforma a comunidade em decoração de uma plataforma. Quero preservar esse critério: quando algo bonito acontece, o produto deve abrir espaço para que o gesto apareça inteiro.
