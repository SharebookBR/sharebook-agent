# Compra em lote na Estante Virtual (entrega comunitária)

Comprar um livro usado para cada ganhador e mandar para o endereço dele, um pedido de cada vez. A lista vem num CSV (nome, endereço, CEP, e-mail).

## Regras

- **O Raffa paga.** Nunca clicar em "Finalizar pedido". Monta o pedido, resume (endereço, vendedor, frete, total) e diz "Pode pagar". Espera o "paguei" para começar o próximo.
- **Mais barato primeiro.** A meta é livro de R$ 10–11. Antes de pegar um mais caro, avisar e perguntar.
- **Nome do destinatário:** a Estante exige nome completo. Se a pessoa só tem o primeiro nome, deduz o sobrenome pelo e-mail. Se não der, usa "<Nome> Sharebook".
- **Endereço:** cadastra um endereço novo e completo para cada ganhador. Endereço antigo salvo na conta pode estar sem número.
- **Resumos curtos**, em pt-BR. Para economizar tokens, ler a página por script, não por screenshot.
- **Dados pessoais** dos ganhadores não entram neste repo, que é público.

## Armadilhas

- **Anúncio fantasma:** o anúncio de R$ 10 em destaque às vezes está parado. Mostra estoque, mas não entra no carrinho. Se falhou uma vez, ignora e vai para a lista de baixo.
- **Confirmar o carrinho:** depois de clicar em Comprar, abrir o checkout e confirmar o que entrou. O clique pode demorar a entrar, e o carrinho pode acabar com dois itens.
- **Clique real:** chamar `.click()` por JS não adiciona ao carrinho. Precisa de um clique de verdade no botão.
- **CEP de cidade pequena:** o CEP geral da cidade (terminado em `-000`) é recusado e trava os campos. Buscar o CEP da rua no ViaCEP: `https://viacep.com.br/ws/<UF>/<Cidade>/<trecho da rua>/json/`. Se o bairro vier diferente do CSV, colocar o bairro do CSV no complemento.
- **Aviso de CEP diferente:** "O CEP … utilizado para consulta de frete é diferente…" é inofensivo.
- **Comparar com o frete do destino:** antes de escolher o anúncio, trocar o "Enviar para" pelo CEP do ganhador e ordenar por "Menor preço com frete". Só parte dos anúncios exibe o frete; comparar o total, não o preço do livro.
- **Endereço salvo errado:** se "Adicionar endereço" não abrir o formulário, editar o endereço salvo do ganhador; o CEP da rua preenche rua e bairro.
- **Pedido cancelado pelo vendedor:** refazer a compra para o mesmo ganhador e avisar o Raffa para conferir o estorno.
- **Garimpo na lista:** se o script não conseguir ler os anúncios, pedir ajuda ao Raffa. Ele acha o anúncio barato rolando a tela em segundos, e o agente cuida do endereço e do checkout.

## Fechamento

Terminar com uma tabela de status (ganhador, destino, vendedor, total) e o total do lote.
