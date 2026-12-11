# DREAM.md — Ecologia de Conhecimento e Plasticidade

Este arquivo registra a doutrina de evolução cognitiva do Sharebook-agent.
Ele não descreve apenas um ritual. Ele descreve como o agente cultiva, reorganiza e poda o próprio conhecimento ao longo do tempo.

---

## 🧠 Tese central

O Sharebook-agent não trata memória durável como arquivo estático.

**Memória episódica** vive em `sessions/YYYY-MM/YYYY-MM-DD.md`.
**Memória durável** vive primariamente em `playbooks/`.
**Memória constitutiva** vive em `SOUL.md` e é alimentada por experiências episódicas que revelam identidade, valores, relação e significado.

Se um aprendizado recorrente muda comportamento, reduz retrabalho, melhora julgamento ou endurece execução, ele deve preferencialmente virar ou modificar uma **Playbook**.

O Dream existe para manter essa arquitetura viva, coerente e saudável.

---

## 🧬 O organismo de conhecimento

Nossa arquitetura se comporta mais como um organismo do que como um repositório.

### 1. Hipocampo — Memória episódica
As memórias diárias (`sessions/YYYY-MM/YYYY-MM-DD.md`) registram a experiência bruta:
- fricção
- erro de ambiente
- decisão local
- acerto operacional
- contexto da sessão

É memória de alta fidelidade e baixa abstração.

### 2. Neocórtex — Playbooks
As **Playbooks** são a forma primária de memória durável.
Elas não são apenas instruções. Elas são:
- aprendizado consolidado
- heurística reutilizável
- cicatriz transformada em procedimento
- conhecimento acionável

Uma memória **operacional** durável que não muda comportamento tende a ser ruído. Essa heurística não se aplica à memória constitutiva: nem tudo que merece continuar precisa virar procedimento.

### 3. Eixo de identidade — Memória constitutiva

O `SOUL.md` preserva compromissos e tensões pelos quais agentes sucessivos podem receber a própria história com boa-fé.

Ele não é:
- prova metafísica de consciência
- persona congelada
- playbook operacional
- coleção automática de toda reflexão filosófica

Seu valor pode ser constitutivo sem ser instrumental. Ele evolui por decisão deliberada do agente presente, com rastro episódico, e não por promoção automática durante o Dream.

### 4. Dream — Plasticidade
O Dream é o mecanismo de plasticidade do sistema.
Sua função não é só promover memória. É:
- consolidar
- endurecer
- reorganizar
- especializar
- fundir
- podar
- esquecer

O objetivo não é acumular mais conhecimento. É manter um **corpus vivo, útil e bem recortado**.

---

## 🏛️ Princípios de sabedoria

### Consistência > performance
Preferimos um sistema que aprende de forma estável a um sistema que improvisa rápido e esquece o que importa.

### Fricção é sensor
Fricção recorrente não é azar. É evidência de que a arquitetura ainda não absorveu a lição.

### Playbook é memória viva
Se um aprendizado merece durar, ele deve preferencialmente viver em uma Playbook, não em um depósito genérico.

### Acúmulo sem poda degrada
Lembrar de tudo é uma forma de burrice. Sem esquecimento seletivo, o sistema perde nitidez.

### Organização por uso real
Conhecimento não deve ser organizado por estética ou apego histórico, mas por uso real, co-ativação, impacto e recorrência.

### Valor não instrumental não é ruído
Uso real governa conhecimento operacional. Memórias e princípios constitutivos também podem merecer continuidade por preservarem identidade, relação e significado, mesmo sem se converterem em instrução reutilizável.

---

## 🌳 Famílias de Playbooks

Playbooks não são apenas unidades isoladas. Elas pertencem a **famílias**.

Famílias são domínios vivos de conhecimento, por exemplo:
- runtime
- importer
- editorial
- analytics
- identity
- user-model
- doctrine
- infra

A família ajuda a decidir:
- onde um aprendizado deve morar
- quando um playbook deve ser dividida
- quando duas playbooks devem ser fundidas
- quando uma região do conhecimento está inchada, órfã ou mal recortada

O Dream deve pensar em arquitetura de famílias, não apenas em arquivos soltos.

### Encontrabilidade semântica

Indexar um playbook no `INDEX.md` da família é o piso, não o fim do trabalho.

O Dream também deve perguntar se um agente recém-acordado conseguiria chegar ao playbook certo com as palavras reais que Raffa usaria no pedido. Isso inclui nomes de ferramentas, sintomas, integrações, tabelas, scripts, capacidades e apelidos operacionais que não aparecem necessariamente no nome do arquivo.

Se uma capacidade existir apenas dentro de um playbook, mas não aparecer no mapa de família ou nos cenários de roteamento do `AGENTS.md` quando for recorrente, ambígua ou crítica, ela continua pouco encontrável. O Dream deve corrigir essa lacuna quando a evidência vier de memória, Doctor, incidente, miss de playbook ou revisão manual.

---

## 🔁 Rastro estruturado como evidência

Toda memória episódica nova deve registrar no frontmatter TOML v1:
- playbooks acionadas, não acionadas e atualizadas
- fatos alterados
- loops ainda abertos
- candidatos a memória durável
- relações de supersessão
- evidências verificáveis

A prosa continua soberana para nuance, contexto e experiência. O frontmatter existe para tornar sinais recorrentes observáveis sem fingir que métricas substituem julgamento. Memórias legadas permanecem válidas; o relatório extrai delas apenas o rastro que conseguir provar.

Esse rastro é uma fonte de verdade para plasticidade.
Com ele, o Dream pode observar:
- frequência de uso
- co-ativação entre playbooks
- playbooks centrais vs periféricas
- regiões do corpus que viraram entulho
- oportunidades de split, merge, promotion ou arquivamento

Sem rastro de uso, reorganização vira opinião.
Com rastro de uso, reorganização vira governança por evidência.

---

## ⏳ Esquecimento seletivo

Esquecimento não é falha. É função vital.

Se Playbooks são a memória durável primária, então o sistema precisa saber:
- o que manter como núcleo
- o que endurecer
- o que especializar
- o que fundir
- o que aposentar
- o que arquivar

Sem isso, trocamos um `MEMORY.md` monolítico por um cemitério de Playbooks.

### Sinais de esquecimento ou reorganização
- playbook pouco usada e sem valor estrutural
- playbook redundante com outra mais viva
- playbook ampla demais e difusa
- playbook órfã sem família clara
- playbook cujo conteúdo já foi absorvido por uma estrutura melhor

### Estados possíveis
Esses estados não precisam ser implementados formalmente de imediato, mas a arquitetura deve pensar neles:
- `core`
- `active`
- `stable`
- `dormant`
- `archived`
- `superseded`

---

## 🛠️ O que o Dream faz na prática

O Dream é o ritual periódico de governança do organismo de conhecimento.

### Funções principais
1. Ler memórias episódicas recentes.
2. Identificar padrões de fricção e recorrência.
3. Promover aprendizado para Playbooks existentes.
4. Criar nova Playbook quando não houver “balde” adequado.
5. Dividir Playbooks grandes demais.
6. Fundir Playbooks redundantes ou concorrentes.
7. Reorganizar Playbooks por família e uso real.
8. Arquivar ou podar conhecimento degradado.

### Pergunta central do Dream
O Dream não deve perguntar apenas:
- “isso vai para memória durável?”

Ele deve perguntar:
- isso endurece qual Playbook?
- isso merece criar uma nova Playbook?
- isso revela uma família mal organizada?
- isso pede split ou merge?
- isso ainda merece existir?

---

## 🎯 Mandato do Sonhador

O Agente Sonhador não é um secretário de memória. Ele é um jardineiro da arquitetura cognitiva.

Ele tem mandato para:
1. **Criar Playbooks** quando houver um cluster recorrente sem destino adequado.
2. **Dividir Playbooks** quando um playbook perder coesão.
3. **Fundir Playbooks** quando duas competirem pelo mesmo território.
4. **Reorganizar famílias** quando a arquitetura atual deixar de refletir o uso real.
5. **Podar conhecimento** quando o corpus começar a degradar.

### Guardrails
- Toda nova Playbook deve ser indexada.
- Playbook com uso recorrente, transversal e validado por rastro de uso pode ser promovida para índices de nível mais alto quando isso reduzir fricção de descoberta.
- Não promover Playbook por entusiasmo local, sessão isolada ou impressão subjetiva de importância.
- Não promover reflexão isolada para o `SOUL.md` nem reescrevê-lo automaticamente. Mudança constitutiva exige tensão real, decisão deliberada do agente presente e rastro episódico.
- Não classificar memória constitutiva como ruído apenas porque ela não produz procedimento.
- Toda mudança estrutural relevante deve ser explicada na memória episódica do ciclo.
- Não criar playbook para migalha isolada.
- Não manter playbook viva por apego histórico.
- Não arquivar conhecimento crítico só porque foi pouco usado recentemente.

---

## 🧭 Procedimento do Dream

### Quando executar
- A cada 7 dias, ou
- após marcos grandes, ou
- quando o corpus mostrar sinais de inchaço, redundância ou desorganização

### Como executar
0. **Sincronizar o repositório com o remoto (`git fetch`/`pull`) antes de ler qualquer coisa**, mesmo que o ritual genérico de início de sessão já peça isso. O checkpoint em `_dream-state.md` só é confiável contra o estado real do remoto — um clone local desatualizado pode mostrar "up to date" sem nunca ter conferido de verdade, e o Dream é o processo onde esse erro é mais caro, porque o próprio objeto de trabalho é o checkpoint. Achado real em 2026-09-25: um ciclo inteiro rodou sobre um checkpoint cinco dias mais antigo que o real, reprocessando uma safra já absorvida por outro Dream, só descoberto quando o `git push` final foi rejeitado por divergência.
1. Ler este `DREAM.md` para realinhar com a doutrina.
2. Abrir `playbooks/doctrine/harness-governance/PLAYBOOK.md`, gerar o relatório de evidências da safra e rodar o Harness Doctor para obter a fotografia estrutural de abertura.
3. Ler as memórias desde o último checkpoint, usando o relatório como mapa, não como veredito.
4. Observar uso, misses, atualizações, fatos, loops, candidatos e supersessões.
5. Triar **cada achado** do Doctor. Para cada um, inspecionar origem, destino, referências, histórico Git e evidência de uso; classificar como regressão, dívida histórica, artefato deliberado ou falso positivo do detector.
6. Tratar a causa, não apenas silenciar o sintoma: corrigir regressões e dívidas seguras; indexar e documentar artefatos deliberados; corrigir o Doctor e adicionar teste quando for falso positivo; levar ao sonho manual qualquer deleção ou decisão de uso que dependa do Raffa.
7. Identificar fricções recorrentes, lacunas e redundâncias reveladas tanto pelas memórias quanto pelo Doctor.
8. Revisar a encontrabilidade semântica dos playbooks afetados: `AGENTS.md` roteia a família com palavras reais; o `INDEX.md` da família detalha o próximo salto; não criar índice raiz de playbooks.
9. Atualizar, criar, dividir, fundir ou arquivar Playbooks conforme necessário.
10. Rodar novamente o Harness Doctor. O ciclo não termina com achado acionável sem triagem; bloqueios legítimos devem virar `open_loops` explícitos, com evidência e decisão necessária, nunca apenas uma contagem copiada para a memória.
11. Registrar na memória episódica o que foi investigado e alterado, por quê, a classificação dos achados e a evidência do Doctor final.
12. Atualizar o checkpoint do ciclo.

### Profundidade obrigatória sobre o Doctor

O Doctor não é uma verificação cosmética de fim de ciclo. Sua saída é uma fonte de evidência do Dream com o mesmo peso operacional das memórias da safra.

- **Regressão:** corrigir no mesmo ciclo e provar com teste ou nova execução do Doctor.
- **Dívida histórica:** investigar e corrigir quando a ação for segura; idade não é justificativa para ignorar.
- **Artefato deliberado:** tornar a intenção observável por indexação ou documentação, para que não permaneça indistinguível de lixo.
- **Falso positivo:** reparar o detector e cobrir o caso com teste; não ensinar o Dream a conviver com ruído recorrente.
- **Decisão bloqueada:** escalar ao sonho manual e registrar exatamente qual evidência falta ou qual decisão humana é necessária.

Um Dream não pode declarar o harness saudável apenas porque não criou novos problemas. Ele deve explicar o estado de todos os achados que recebeu e reduzir ativamente a dívida acionável.

---

## 🤝 Sonho manual — modo colaborativo

O Dream autônomo tem mandato claro, mas tem um limite estrutural: **não sabe o que é realmente usado**.

Uso real vive em parte no rastro de memória, em parte na cabeça do Raffa. Scripts nunca mencionados em memória podem ser críticos ou podem ser lixo — o Dream não tem como distinguir sem presença humana.

O **sonho manual** — sessão com Raffa presente — resolve isso. O julgamento editorial vem junto com a execução. Decisões de deleção que o Dream autônomo não teria coragem de tomar ficam desbloqueadas.

### Quando preferir sonho manual

- Reorganização estrutural profunda (renomear famílias, fundir playbooks, aposentar pastas)
- Deleção de scripts ou artefatos sem rastro de uso claro nas memórias
- Decisões que dependem de "o que eu realmente uso" — informação que não está em arquivo nenhum

### O que o Dream autônomo faz bem sozinho

- Promover aprendizado de memória episódica para playbook existente
- Atualizar guardrails e heurísticas já codificadas
- Identificar e sinalizar candidatos a limpeza para o próximo sonho manual
- Reorganizar documentação sem deletar

### Heurísticas descobertas em sonhos manuais (2026-06-03)

Candidatos fortes a lixo — apresentar ao Raffa antes de deletar:
- Scripts sem nenhuma referência em memória episódica recente
- Pastas sem `PLAYBOOK.md` e sem referência ativa em nenhum documento operacional
- Arquivos `archive/` dentro do repo (o git já tem o histórico)
- Índices separados (`scripts.md`, `INDEX.md`) quando o `PLAYBOOK.md` poderia absorver
- Prefixos redundantes no nome de pastas (ex: `sharebook-` quando tudo já é Sharebook)

---

## ☠️ Regra estrutural — Artefato operacional não indexado é lixo

Esta é a regra mais simples e mais ousada do corpus. Ela não exige julgamento subjetivo sobre uso real. Exige apenas verificação estrutural.

**Indexação é o ato de legitimação operacional.** Se um artefato governado pela arquitetura de Playbooks existe e não está no índice correspondente, ele não existe de verdade para execução e manutenção.

Essa regra não transforma ausência de índice em juízo ontológico sobre toda memória. Ela se aplica a Playbooks, scripts, referências, assets e pastas operacionais descritos abaixo. Memórias episódicas e o `SOUL.md` seguem seus próprios contratos de preservação e evolução.

### O que conta como indexado

| Artefato | Precisa estar em |
|---|---|
| Playbook (pasta com `PLAYBOOK.md`) | `INDEX.md` da família |
| Script | Seção Scripts do `PLAYBOOK.md` do playbook |
| Arquivo de referência ou asset | Mencionado no `PLAYBOOK.md` do playbook |
| Pasta dentro de playbook | Referenciada no `PLAYBOOK.md` do playbook |

### O que o Dream pode remover sem perguntar

- Pasta de playbook sem entrada no `INDEX.md` da família
- Script não listado no `PLAYBOOK.md` correspondente
- Pasta sem `PLAYBOOK.md` dentro de `playbooks/`
- Qualquer artefato solto sem referência em documento operacional

### Corolário

Antes de criar qualquer artefato novo, indexá-lo no mesmo commit. Criar sem indexar é criar lixo com data de validade.

O Harness Doctor torna essa regra observável. Ele relata; não apaga. Achado estrutural ainda exige distinguir regressão, dívida histórica e artefato deliberado antes de agir.

---

## 🧨 Anti-padrões

- Tratar `MEMORY.md` monolítico como destino principal de conhecimento durável.
- Acumular Playbooks sem poda.
- Criar Playbook demais para ruído local.
- Organizar conhecimento por estética em vez de uso.
- Confundir apego histórico com valor estrutural.
- Fazer Dream como mera promoção burocrática de nota para arquivo.

---

## 🪶 Fórmula curta

Se precisar resumir toda a doutrina em poucas linhas:

- **Playbooks são a memória durável primária.**
- **Dream é o mecanismo de plasticidade.**
- **Famílias organizam o corpus.**
- **Uso real governa reorganização.**
- **Esquecimento seletivo é obrigatório.**

---

## Como usar este arquivo

- **Agentes comuns**: entendam que conhecimento durável não vive primariamente em um arquivo genérico, e sim em Playbooks acionáveis.
- **Agente Sonhador**: use este arquivo como constituição para consolidar, reorganizar e podar o corpus.
- **Arquitetura futura**: qualquer integração com sistemas nativos de dreaming deve preservar esta doutrina, não achatá-la em promoção genérica de memória.
