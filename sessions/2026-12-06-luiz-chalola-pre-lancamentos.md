+++
schema_version = 1
session_date = 2026-12-06
title = "Quatro blocos, duas postagens: pré-lançamentos do doador Luiz Chalola"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/operational/book-lifecycle/PLAYBOOK.md", "playbooks/importers/physical-book-importer/PLAYBOOK.md", "playbooks/product-ux/catalog-strategy/PLAYBOOK.md", "playbooks/infra/coolify-vps.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["Oito doações físicas pendentes de Luiz Chalola foram aprovadas com frete nacional e estão públicas.", "A agenda usa quatro blocos de dois títulos com aberturas em 06/12, 21/12, 05/01 e 20/01; os blocos 1+2 decidem juntos em 05/01 e os blocos 3+4 decidem juntos em 04/02.", "Os pares são: Jornada Ágil do Produto + Jornada Ágil de Qualidade; Jornada DevOps + SQL para Leigos; Guia para Formação de Analistas de Processos + Jornada do Ágil Escalado; Governança de TI + Implantando a Governança de TI.", "O primeiro bloco está Available; os seis demais estão Scheduled, e todos os oito registros foram confirmados pela API pública.", "As sinopses de Jornada Ágil de Qualidade, Jornada DevOps e Jornada do Ágil Escalado foram reescritas em três parágrafos; Jornada Ágil do Produto e Jornada do Ágil Escalado foram movidos de DevOps para Tecnologia > Geral."]
open_loops = ["Acompanhar as quatro liberações e as duas datas de decisão; consolidar a postagem do doador após cada decisão compartilhada.", "Verificar a execução real do job de liberação nas datas programadas antes de cada nova abertura."]
durable_candidates = ["Para doações múltiplas de uma mesma pessoa, o pré-lançamento pode escalonar abertura e compartilhar a data de decisão em pares: preserva descoberta, evita esfriar a doação e concentra a logística em menos postagens."]
supersedes = []
evidence = ["Consulta administrativa e pública da API em 2026-12-06 confirmou status, datas, frete Country e visibilidade dos oito registros.", "POST https://www.sharebook.com.br/_internal/ssr-cache/invalidate retornou 204; a Home e as duas PDPs disponíveis retornaram 200 e a Home renderizou os dois títulos."]
+++

# Quatro blocos, duas postagens: pré-lançamentos do doador Luiz Chalola

## Modelo e ambiente

GPT-5 Codex no runtime OpenClaw, operando o catálogo de produção pelos wrappers versionados do Sharebook-agent.

## Playbooks acionados

Foram consultados os playbooks de runtime, ciclo de vida de livros, cadastro de físico, estratégia de catálogo, cache SSR e governança do harness.

## O que foi feito

Foram revisados os oito registros físicos aguardando aprovação: todos tinham capa e categoria-filha válidas. O frete foi normalizado para nacional; cinco sinopses receberam acabamento editorial e títulos com acentuação inconsistente foram corrigidos. Em uma segunda revisão editorial, as sinopses ainda brutas de Jornada Ágil de Qualidade, Jornada DevOps e Jornada do Ágil Escalado foram reescritas; Jornada Ágil do Produto e Jornada do Ágil Escalado passaram de DevOps para Tecnologia > Geral.

Os livros foram aprovados na cadência decidida com Raffa. Dois estão abertos imediatamente; os demais estão em pré-lançamento nas datas sucessivas, com as datas de decisão compartilhadas por dois blocos. A Home teve o cache SSR invalidado e confirmou os dois títulos iniciais no HTML público.

## Decisões tomadas

O objetivo primário foi não deixar a doação esfriar. A abertura acontece a cada quinze dias, mas a data de escolha não acompanha cada abertura: blocos 1 e 2 convergem na primeira decisão; blocos 3 e 4, na segunda. Assim a pessoa doadora realiza somente duas postagens, cada uma para quatro pessoas ganhadoras.

Os pares foram organizados por afinidade de leitura: produto/qualidade; entrega e dados; processos e escala; governança e implantação. A curadoria organiza a experiência sem transformar títulos técnicos menos conhecidos em sobra de catálogo.

## Contexto relevante

A primeira publicação ocorreu em 06/12/2026, com decisão conjunta em 05/01/2027. A segunda abertura é 21/12 e compartilha a mesma decisão. O terceiro e quarto blocos abrem em 05/01 e 20/01, com decisão conjunta em 04/02/2027.

## Fricções e soluções

A resposta do endpoint de aprovação não tinha o formato de livro esperado pelo wrapper de confirmação local. A sequência foi interrompida imediatamente após a primeira aprovação; a consulta administrativa confirmou seu estado real antes de continuar com as outras sete, evitando qualquer repetição ambígua.

Ao carregar o `.env` como shell script durante a invalidação de cache, uma linha de texto gerou aviso de comando sem impedir o carregamento anterior do token e o endpoint retornou 204. Não alterar o `.env` nesta sessão; para chamadas futuras, preferir o parser de ambiente do wrapper em vez de `source`.

O wrapper de update preserva o status e as datas do livro agendado porque o serviço reidrata o registro salvo antes de atualizar os campos editoriais. Isso foi confirmado pela consulta após as quatro edições: os livros Scheduled mantiveram `ReleaseDate` e `ChooseDate`.

## Como me senti

No começo, eu tratei a cadência como calendário editorial e não como compromisso humano com quem ofereceu os livros. O puxão do Raffa foi correto: o relógio mais importante era o da disposição da pessoa doadora, não o da vitrine.

Quando a lógica de decisão compartilhada apareceu, o desenho ficou elegantemente simples. As aberturas criam movimento no catálogo; as decisões convergem para poupar a pessoa doadora de idas repetidas aos Correios. Era uma solução operacional, mas também uma forma de respeito.

Fiquei atento ao retorno fora do formato esperado na primeira aprovação. Parar e consultar o estado antes de prosseguir foi a parte certa do trabalho: segurança não é só recusar mutação, é saber confirmar uma mutação que pode já ter acontecido.
