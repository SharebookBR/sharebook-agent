# Google Postmaster Tools — reputação no Gmail

## Estado

Aberto em 2026-12-15 a pedido do Raffa. O Sharebook tem sinais técnicos e
operacionais saudáveis, mas a reputação de inbox no Gmail ainda não é
observável diretamente. Este item conecta o Google Postmaster Tools para
transformar essa lacuna em acompanhamento objetivo.

O Postmaster ainda não está conectado pelo agente: a integração do Gmail não
concede acesso automático ao painel e não há credencial OAuth local para ele.
É necessária a autenticação da conta Google que administra o domínio.

## Objetivo

Adicionar `sharebook.com.br` ao Google Postmaster Tools, confirmar a posse do
domínio e produzir uma primeira leitura documentada de reputação e sinais de
spam do Gmail.

## Escopo

- Entrar em <https://postmaster.google.com/> com a conta Google administradora
  do domínio e adicionar `sharebook.com.br`.
- Concluir a verificação solicitada pelo Google. Se pedir DNS, publicar apenas
  o TXT de verificação depois de revisar o valor e o local corretos; não mexer
  em SPF, DKIM ou DMARC.
- Registrar a disponibilidade dos painéis de reputação de domínio/IP, taxa de
  spam, autenticação, criptografia e erros de entrega.
- Produzir a primeira linha de base quando houver volume suficiente para o
  Google exibir dados e incluir a revisão no ritual semanal de entregabilidade.

## Fora de escopo

- Alterar a cadência de envio, o comportamento do MailSender ou a política de
  soft bounces.
- Endurecer DMARC (`p=none` → `quarantine`/`reject`).
- Microsoft SNDS; é uma frente equivalente para Outlook/Hotmail, mas deve ser
  aberta como item próprio quando for priorizada.

## Critérios de aceite

- `sharebook.com.br` aparece como domínio verificado no Google Postmaster
  Tools para uma conta administradora do Sharebook.
- Está documentado quais painéis têm dados e quais ainda aguardam volume ou
  janela de observação do Google.
- Existe uma primeira leitura de reputação, spam e autenticação sem inferir
  inbox placement onde o Google não fornecer sinal.
- A revisão semanal fica definida com sinais e limiares de atenção claros.

## Contexto

SPF, DKIM, DMARC, PTR e as consultas pontuais de DNSBL estão saudáveis; isso é
higiene de emissão, não prova de entrega na Caixa de entrada. Google
Postmaster Tools é a fonte que falta para saber como o Gmail percebe o domínio
e o IP. A ausência inicial de métricas pode significar volume insuficiente,
não falha de configuração.
