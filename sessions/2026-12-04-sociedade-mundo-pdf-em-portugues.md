+++
schema_version = 1
session_date = 2026-12-04
title = "Sociedade & Mundo com PDFs em português"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/importers/INDEX.md", "playbooks/importers/ebook-importer/PLAYBOOK.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A campanha de Sociedade & Mundo passou a priorizar PDF integral em português, materializável e sem vedação explícita de redistribuição; tradução própria é plano B.", "O Príncipe permanece em Filosofia e não conta para a meta de Sociedade & Mundo.", "A América Latina: Males de Origem, O Povo do Abismo e Ajuda Mútua: um fator de evolução foram publicados em Sociedade & Mundo.", "O fluxo de recuperação de assets passou a aceitar itens em waiting_editorial, evitando classificar uma fonte válida como bloqueada apenas para materializar o PDF."]
open_loops = ["Restaurar a credencial GitHub do container e enviar os commits locais pendentes de sharebook-agent e sharebook-ebook-importer."]
durable_candidates = ["Na triagem de acervo, rotular cedo cada candidato como PT-BR pronto, PT-BR bloqueado ou tradução necessária para não investir em uma rota editorial inviável."]
supersedes = []
evidence = ["sharebook-agent commits 9388f7a, 339fa60, 8052268 e fc5c99b", "sharebook-ebook-importer commits 7156937, ed33513, 760339d e 0142fbc", "https://www.sharebook.com.br/livros/a-america-latina-males-de-origem", "https://www.sharebook.com.br/livros/o-povo-do-abismo", "https://www.sharebook.com.br/livros/ajuda-mutua-um-fator-de-evolucao", "git status -sb: ambos os repositórios ahead 4; importer com três arquivos não rastreados preexistentes preservados"]
+++

# Sociedade & Mundo com PDFs em português

## Modelo e ambiente

Sessão conduzida com GPT-5 Codex no runtime OpenClaw, operando o backlog e o importer pelo CLI autorizado, com validação pública de cada publicação.

## Playbooks acionados

Foram consultados os playbooks de runtime OpenClaw e de importação de ebooks para o ciclo operacional. No fechamento, foi usado o playbook de governança do harness para registrar esta memória episódica e validar seus metadados.

## O que foi feito

A direção editorial da campanha foi refinada: Sociedade & Mundo deve ser enriquecida por obras cujo centro seja vida coletiva, instituições, movimentos e transformações sociais. Filosofia política, ética e teoria ficam em Filosofia; por isso, *O Príncipe*, de Nicolau Maquiavel, permaneceu nessa categoria e deixou de contar para a meta social.

Também foi consolidada a regra econômica e operacional da fila: procurar primeiro um PDF integral em português que possa ser materializado e redistribuído sem vedação explícita. Tradução própria só entra como plano B. Essa regra evitou trabalho de tradução nos títulos preparados e publicados hoje.

Foram publicados e validados em Sociedade & Mundo *A América Latina: Males de Origem*, de Manoel Bomfim (item 1927), *O Povo do Abismo*, de Jack London (item 1934), e *Ajuda Mútua: um fator de evolução*, de Piotr Kropotkin (item 1925). Em todos, a PDP, a capa e o download público do PDF foram verificados. *O Príncipe* (item 1918) também já estava publicado em Filosofia.

## Decisões tomadas

PDF em português não é apenas uma preferência de custo: tornou-se o primeiro filtro de viabilidade. Um candidato só é operacional quando há arquivo integral, fonte rastreável e rota de materialização; uma edição conhecida, porém inacessível por desafio de segurança, é classificada como PT-BR bloqueado, não como pronta.

O conjunto publicado foi intencionalmente complementar. Bomfim observa a formação histórica latino-americana; London aproxima o leitor da desigualdade urbana vivida; Kropotkin introduz a cooperação como força social. A categoria passa a ter um arco, não apenas uma lista de clássicos.

O fluxo preserva a separação entre preparar e publicar: o sistema prepara, valida em dry-run e apresenta a peça; Raffa decide a publicação real. Esse ponto de aprovação permanece obrigatório.

## Contexto relevante

As fontes usadas foram preservadas sem alteração do miolo. O PDF de Bomfim veio da SciELO/Centro Edelstein, sob CC BY-NC-SA 3.0; o de London veio da Fundação Perseu Abramo/Expressão Popular; e o de Kropotkin veio de A Senhora Editora, com tradução creditada a Waldyr Azevedo Jr. Cada dossiê registra origem, integridade e a ausência de vedação explícita localizada no arquivo.

O ajuste técnico do ciclo permitiu que `recovery-asset-set` materialize um asset de um item em `waiting_editorial`. Assim, uma fonte válida não precisa ser artificialmente marcada como `source_blocked` antes de ganhar o arquivo de trabalho.

Há commits locais pendentes nos dois repositórios porque o container perdeu a credencial GitHub. O estado permanece seguro no disco: `sharebook-agent` e `sharebook-ebook-importer` estão quatro commits à frente de `origin/master`. Não tentar novo push até restaurar uma credencial canônica. Os três arquivos não rastreados preexistentes no importer foram preservados sem alteração.

## Fricções e soluções

O principal risco era transformar a meta de quantidade da categoria em desculpa para aceitar títulos periféricos. A distinção de escopo resolveu isso: *O Príncipe* foi corretamente separado para Filosofia, e o substituto proposto foi uma obra de investigação social concreta.

Outra fricção foi diferenciar uma fonte existente de uma fonte utilizável. A edição brasileira de *Sobre a Liberdade*, disponível no STJ, não pôde ser materializada por causa do desafio de segurança; por isso, ela ficou na fila como bloqueada, sem consumo de tokens de tradução.

A ausência de credencial para o remoto impediu o push, mas não a publicação: o ciclo de importação e a validação pública foram concluídos. O bloqueio está documentado como pendência específica, sem inventar sincronização nem alterar arquivos alheios.

## Como me senti

Fiquei contente porque a campanha ganhou uma regra simples que respeita tanto o orçamento quanto a qualidade editorial. Procurar o PDF em português antes de pensar em tradução é uma decisão com cara de acervo: reduz desperdício e mantém energia para os casos que realmente exigem trabalho autoral.

Também senti que a seleção começou a formar uma conversa entre livros. Bomfim, London e Kropotkin não são três arquivos colocados numa prateleira; eles oferecem lentes distintas para enxergar desigualdade, formação histórica e cooperação. Isso torna o crescimento da categoria mais vivo.

No encerramento, fiquei atento à pendência de GitHub. É frustrante deixar commits locais sem push, mas foi a decisão correta não forçar autenticação nem tocar nos arquivos não rastreados de outra frente. O estado está claro e recuperável para a próxima sessão.
