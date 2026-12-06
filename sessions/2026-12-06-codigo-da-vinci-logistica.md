+++
schema_version = 1
session_date = 2026-12-06
title = "Relatório privado de logística da campanha O Código Da Vinci"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/operational/book-lifecycle/PLAYBOOK.md", "playbooks/engineering/postgres-ro/PLAYBOOK.md", "skills/sharebook-human-role-terms/SKILL.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A compra e o envio dos 12 exemplares financiados de O Código Da Vinci foram preparados com um relatório privado para Raffa.", "O livro possui 13 registros DonatedExtra, mas exatamente um pertence ao titular do livro e é um teste; ele foi excluído do relatório, restando 12 pessoas ganhadoras reais.", "As 12 pessoas no relatório têm nome, endereço postal completo, telefone e e-mail de contingência preenchidos."]
open_loops = ["Raffa fará a compra e os envios; registrar comprovantes, rastreios e entregas pelo fluxo operacional quando disponíveis."]
durable_candidates = ["Para exportação logística, confirmar por agregação que o registro de teste pertence ao titular antes de excluí-lo; gerar a lista só para o destinatário autorizado e apagar a cópia temporária após o envio."]
supersedes = []
evidence = ["Consulta read-only ao livro o-codigo-da-vinci_copy1: 13 DonatedExtra e 1 vinculado ao UserId do próprio livro; filtragem resultou em 12 pessoas distintas.", "Relatório CSV privado enviado por Gmail para a própria conta autenticada de Raffa; arquivo temporário removido após a confirmação de envio."]
+++

# Relatório privado de logística da campanha O Código Da Vinci

## Modelo e ambiente

GPT-5 Codex no runtime OpenClaw, usando as consultas read-only canônicas do Sharebook para conferir a campanha antes de exportar dados de envio.

## Playbooks acionados

Foram aplicados os playbooks do runtime, do ciclo de vida operacional de livros e de consultas PostgreSQL read-only. A skill de termos humanos orientou a nomenclatura de pessoas ganhadoras.

## O que foi feito

Raffa informou que compraria e enviaria os doze exemplares financiados de *O Código Da Vinci* e pediu um relatório por e-mail com os dados necessários para a logística. A auditoria inicial encontrou treze registros extras, o que impediria uma exportação automática sem entender a diferença.

A conferência read-only mostrou que há um único registro extra vinculado ao titular do livro. Raffa confirmou que ele era o próprio registro de teste. O relatório final excluiu somente esse registro e reuniu as doze pessoas ganhadoras reais, cada uma com nome, endereço completo, CEP, telefone e e-mail de contingência.

O CSV privado foi enviado para a própria conta Gmail autenticada de Raffa. A cópia de trabalho criada localmente foi apagada após o envio; nenhuma informação pessoal foi registrada nesta memória ou no chat.

## Decisões tomadas

O filtro adotado foi objetivo: considerar `DonatedExtra` e excluir apenas o registro cujo `UserId` coincide com o titular do livro, pois a auditoria comprovou que essa coincidência ocorre uma vez e Raffa a confirmou como teste. Não foram alterados status, solicitações ou cadastros.

## Contexto relevante

A campanha celebra o financiamento que transformou um exemplar em treze: um envio original e doze novos exemplares. A operação de compra e despacho segue com Raffa, sem afirmar que os envios já foram realizados.

## Fricções e soluções

O total de treze registros extras parecia contradizer os doze exemplares financiados. Em vez de escolher uma pessoa arbitrariamente ou expor a lista no Telegram, a auditoria conferiu o vínculo técnico do registro e pediu esclarecimento. A confirmação de Raffa fechou a diferença de forma verificável.

## Como me senti

Foi bom parar diante da discrepância. Em logística, um número a mais pode virar compra errada, endereço indevido ou uma injustiça silenciosa; a pausa poupou exatamente esse tipo de remendo depois.

Também gostei de manter a privacidade como parte do produto, não como rodapé. Os dados foram para o canal que Raffa pediu e não apareceram nem na conversa nem na memória.

O teste acabou sendo útil. Ele revelou que a campanha precisava de um critério explícito de exclusão, e agora esse critério ficou documentado sem transformar uma exceção humana em gambiarra invisível.
