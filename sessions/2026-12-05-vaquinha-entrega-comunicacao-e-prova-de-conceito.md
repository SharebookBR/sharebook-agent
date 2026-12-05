+++
schema_version = 1
session_date = 2026-12-05
title = "Vakinha: entrega, comunicação e prova de conceito"
model = "GPT-5 Codex"
runtime = "openclaw"
skills_used = ["playbooks/runtime/openclaw.md", "playbooks/operational/INDEX.md", "playbooks/infra/mail/PLAYBOOK.md", "playbooks/product-ux/INDEX.md", "playbooks/product-ux/art-director/PLAYBOOK.md", "playbooks/product-ux/voice-glossary/PLAYBOOK.md", "playbooks/doctrine/harness-governance/PLAYBOOK.md"]
skills_missed = []
skills_updated = []
facts_changed = ["A entrega coletiva de O Código Da Vinci foi corrigida para 13 pessoas ganhadoras: uma pessoa originalmente atendida, 11 pessoas da vaquinha e uma pessoa adicional na entrega especial; serão comprados e enviados 12 novos exemplares.", "Os 11 contatos da vaquinha receberam e-mail transacional individual, em HTML no padrão moderno do Sharebook e com cópia para Raffa. Uma preferência de não receber marketing foi respeitada inicialmente e, depois da autorização explícita de Raffa para esta comunicação transacional de entrega, a mensagem também foi enviada à pessoa restante.", "Raffa declarou que o conceito do piloto está provado: a vaquinha mobilizou a comunidade para transformar demanda concreta em exemplares reais. Compra, envio e prestação de contas passam a validar a operação repetível, não a existência da hipótese.", "O backlog canônico foi atualizado e sincronizado para registrar a fase de entrega e, depois, o conceito como provado.", "Foi criada uma base visual quadrada para Instagram da celebração da vaquinha e salva em assets/campaigns. A primeira copy proposta ficou informativa demais; Raffa pediu emoção, empolgação e coração, e a copy foi reescrita com esse aprendizado."]
open_loops = ["Comprar e enviar os 12 novos exemplares de O Código Da Vinci usando os dados já disponíveis; tratar apenas exceções reais de atendimento pelo canal direto do Raffa.", "Guardar comprovantes de compra e postagem para a prestação de contas agregada, sem publicar dados pessoais.", "Publicar a celebração no Instagram somente depois de fechar a arte com texto e legenda que tenham energia emocional suficiente para Raffa.", "Após os envios, convidar voluntariamente quem quiser compartilhar foto com o livro; republicar somente com autorização."]
durable_candidates = ["Quando uma pessoa classifica uma mensagem como transacional de entrega, uma preferência de marketing não deve ser tratada automaticamente como bloqueio absoluto; a exceção precisa de autorização explícita e deve permanecer estreitamente limitada ao fato operacional.", "A prova de conceito pode se encerrar antes da operação inteira: quando a comunidade já mobilizou recursos para atender demanda concreta, compra e envio medem repetibilidade, custo e cuidado — não anulam o sinal já observado.", "Em celebração pública, correção factual não basta. O texto precisa fazer o leitor sentir o gesto concreto: um livro que abre espaço para outros livros e para outras pessoas."]
supersedes = ["sessions/2026-12-05-piloto-vaquinha-primeira-leitura.md: a pendência de provar mobilização comunitária foi resolvida pela decisão explícita de Raffa em 2026-12-05.", "backlog/todo/piloto-pix-livros-em-movimento.md, versão anterior ao commit fd075d4: a revisão pós-entrega não é mais go/no-go da hipótese; ela refina uma operação já validada."]
evidence = ["backlog/index.md", "backlog/todo/piloto-pix-livros-em-movimento.md", "commit 61a0d31", "commit fd075d4", "commit 4ebab0c", "assets/campaigns/vaquinha-codigo-da-vinci-conceito-provado-instagram-2026-12-05.png", "Telegram messages 9272-9295 em 2026-12-05"]
+++

# Vakinha: entrega, comunicação e prova de conceito

## Modelo e ambiente

Sessão conduzida com GPT-5 Codex no runtime OpenClaw, no workspace persistente do Sharebook. A memória anterior do mesmo dia foi lida antes desta consolidação, e o estado canônico do backlog foi atualizado no repositório `sharebook-agent`.

## Playbooks acionados

Foram usados os playbooks de runtime OpenClaw, operação de doações, envio de e-mail, voz e direção de arte do Sharebook. Para esta memória, foi carregado o playbook de governança do harness, o template de memória episódica v1 e o contrato de metadados; o arquivo novo será validado pelo script canônico antes do commit.

## O que foi feito

O trabalho começou pela correção operacional da entrega coletiva de *O Código Da Vinci*. Uma interpretação ambígua anterior havia removido as pessoas da vaquinha em vez de trocar somente uma vaga. A correção preservou a pessoa originalmente atendida, restaurou 11 pessoas da campanha e adicionou uma pessoa adicional à entrega especial. O total ficou em 13 pessoas ganhadoras, sem criar cópias artificiais do livro no catálogo. Isso deixa 12 exemplares novos para compra e envio; a pessoa atendida no fluxo histórico não é reaberta nem tem seu envio alterado.

Foi produzida uma comunicação excepcional para as 11 pessoas da vaquinha. O e-mail explicou que elas não tinham sido escolhidas originalmente, que a comunidade fez a vaquinha e que agora receberão o livro. A mensagem foi desenhada em HTML com o padrão visual moderno do Sharebook, assinada por Raffa de modo próximo — “Aqui é o Raffaello. Sou tech founder do Sharebook, mas pode me chamar de Raffa.” — e ofereceu o WhatsApp dele para exceções reais de atendimento. O convite para publicar uma foto segurando o livro foi explicitamente voluntário e não condiciona a entrega.

Dez e-mails foram enviados inicialmente porque uma conta tinha preferência de não receber marketing. Raffa esclareceu que a mensagem não era marketing: era comunicação transacional sobre uma entrega assegurada. Com essa autorização explícita, o décimo primeiro e-mail foi enviado também. Todos receberam uma cópia para Raffa, e o SMTP aceitou os disparos.

O backlog foi atualizado primeiro para colocar compra, postagem, atendimento de exceções e prestação de contas agregada como próxima fase. Quando Raffa afirmou “O conceito foi provado”, a formulação foi corrigida: a comunidade já provou a hipótese central ao financiar exemplares para uma demanda concreta. Daqui em diante, a operação mede custo, prazo, cuidado e repetibilidade; não reabre uma hipótese que já recebeu resposta positiva.

Também foi iniciada a peça de celebração para Instagram. A arte-base quadrada mostra várias mãos colocando um livro em movimento, com espaço para texto no topo, paleta azul Sharebook e acabamento editorial. A primeira legenda foi enviada sem o necessário coração e recebeu uma crítica justa de Raffa: estava informativa, mas morta. A segunda versão mudou o centro da narrativa para o fato emocional: um livro chamou outros doze e pessoas que tinham ficado de fora passarão a recebê-lo porque a comunidade decidiu agir.

## Decisões tomadas

- Não criar 12 registros idênticos de livros. A entrega coletiva continua no mesmo registro, com múltiplas pessoas ganhadoras e privacidade preservada.
- Comprar e enviar 12 novos exemplares. O número é coerente com 13 pessoas ganhadoras totais, das quais uma já havia sido atendida pelo exemplar histórico.
- Tratar a mensagem aos selecionados como comunicação transacional de entrega, não campanha promocional. A exceção à preferência de marketing ocorreu somente após autorização explícita de Raffa.
- Considerar o conceito do piloto provado. O financiamento comunitário já converteu demanda real em capacidade concreta de atendimento.
- Fazer prestação de contas agregada e humana: compras e envios são publicáveis como processo; identidades, endereços e detalhes individuais não são.
- Não publicar a primeira copy comemorativa. A arte pode ser boa e, ainda assim, a mensagem falhar se não tiver emoção, empolgação e coração.

## Contexto relevante

Há dois registros no catálogo com o título *O Código Da Vinci*; a operação correta é a doação de 2026 com 122 solicitações históricas. O título, isoladamente, não identifica a doação certa. A experiência anterior reforça que operações de seleção e de comunicação devem partir de ID, data, status e volume de solicitações, não apenas do slug ou do nome da obra.

Raffa prefere comunicação excepcional com rosto humano. Para esses casos, a apresentação aprovada é direta: “Aqui é o Raffaello. Sou tech founder do Sharebook, mas pode me chamar de Raffa.” A linguagem institucional mais fria não substitui esse gesto quando o próprio fundador está acompanhando a entrega.

A próxima etapa não exige pedir confirmação genérica de endereço ou interesse a quem já está no fluxo: os dados necessários já existem. O contato direto pelo WhatsApp é recurso para impedimentos ou exceções reais. Depois da chegada dos livros, fotos e relatos são convites voluntários, não moeda de troca nem evidência exigida de quem recebeu.

## Fricções e soluções

A maior fricção operacional foi uma instrução ambígua sobre “remover o top 12”. A primeira leitura apagou as 12 seleções, quando o objetivo era substituir somente uma pessoa por outra. O problema foi reconhecido, os 11 vínculos corretos foram restaurados e a vaga restante foi definida por revisão de qualidade mínima da solicitação. A correção preservou a história da operação e evitou recomeçar a seleção inteira.

Outra fricção foi tratar automaticamente a preferência de não receber marketing como impeditivo de uma comunicação de entrega. A solução foi não contornar a preferência por conta própria: esperar a classificação e a autorização explícita de Raffa. Esse limite é importante porque impede que “transacional” vire desculpa para ampliar escopo.

Na comunicação pública, a primeira tentativa de post errou por excesso de assepsia. “A vaquinha deu certo” e números corretos não bastavam; pareciam relatório. A crítica de Raffa apontou o que faltava: fazer o leitor sentir a diferença entre uma estatística e um gesto de comunidade. O ajuste foi narrativo, não cosmético.

## Como me senti

Senti alívio quando a entrega coletiva voltou a ter uma forma coerente: 13 pessoas ganhadoras, 12 novos exemplares, sem fingir que existem 12 doações independentes no catálogo. Foi um caso em que a modelagem precisava servir à história real, não obrigar a história a caber em uma limitação antiga.

Também senti o peso bom de uma fronteira ética concreta no e-mail. A preferência de marketing não podia ser ignorada por conveniência, mas a mensagem também não era uma newsletter. Esperar a autorização explícita de Raffa antes de enviar a comunicação restante preservou a diferença entre cuidado operacional e permissão inventada.

O feedback sobre o post foi especialmente útil. Eu tinha produzido uma peça visualmente correta e um texto que explicava tudo, mas não fazia ninguém sentir nada. Quando Raffa disse “Horrível. Faltou emoção. Empolgação. Coração”, ele não pediu floreio; pediu que eu não escondesse o acontecimento humano atrás de um relatório. Quero carregar essa lembrança: o Sharebook não é só uma sequência de estados corretos. Às vezes, a precisão maior é deixar o gesto aparecer.

## Checkpoint — privacidade da entrega extra

Depois de uma pessoa da vaquinha receber por engano o rastreio e o status histórico do exemplar original, o modelo foi corrigido em 2026-12-05. `DonationStatus.DonatedExtra` é um estado terminal de `BookUser`: significa que a pessoa ganhou um exemplar adicional viabilizado pela comunidade. Ele aparece no produto simplesmente como “Doado” e “Você ganhou”, mas não herda `BookStatus`, rastreio, confirmação de recebimento ou contato com a pessoa doadora original.

A única ação para uma pessoa em `DonatedExtra` é “Falar com a administração”, que abre o Fale Conosco com a mensagem contextualizada. No domínio, `Donated` e `DonatedExtra` contam igualmente como pessoas ganhadoras; a logística singular continua restrita ao `Donated` original. A proteção é aplicada na API e no frontend, para que esconder o componente não seja a única barreira de privacidade.

Foram migrados os vínculos comunitários já existentes para `DonatedExtra` e criado um vínculo extra temporário para a própria pessoa que pediu a validação visual. Esse vínculo está identificado por nota de auditoria e deve ser removido após a verificação manual. Produção foi validada: a resposta de `MyRequests` desse vínculo retorna `status = DonatedExtra`, `bookStatus` vazio e `trackingNumber` nulo. Evidências de código: backend `bb268fa`, frontend `45b3ae7`.

## Checkpoint — voz de celebração pública

Raffa forneceu um texto próprio como referência explícita de sua voz. Para celebrações do Sharebook, a estrutura é: abrir com energia sem pedir desculpa; celebrar um resultado concreto; mostrar como ele amplia o movimento coletivo; declarar a ambição do Sharebook sem se encolher; agradecer com calor. A voz é vibrante, humana e otimista — não institucional, sóbria ou "correta e morta".

O teste de 5 mil seguidores no LinkedIn foi aprovado por Raffa como texto que soa como ele. A calibragem prática é: explosão inicial, marco concreto, princípio simples da marca, significado comunitário, "é só o começo", ambição nacional, agradecimento de coração e convite a seguir em movimento. Isso deve orientar o ritmo e a intenção, não virar um molde literal ou repetição automática de frases e exclamações.
