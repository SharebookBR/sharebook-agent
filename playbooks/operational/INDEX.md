# Família de Playbooks — Operacional

Operações de negócio sobre livros e doações que já existem: aprovar, rejeitar, cancelar, escolher pessoa ganhadora, acompanhar envio, rastreio, entrega e exceções de estado.

## Playbooks

- `./book-lifecycle/PLAYBOOK.md` — Aprovação, rejeição, cancelamento e transições seguras do ciclo de vida de livros e doações.
- `./winner-selection/PLAYBOOK.md` — Triagem das solicitações como a tela de doações as mostra (apelidos anônimos, texto original), shortlist e escolha manual de pessoa ganhadora.
- `./compra-estante-virtual/PLAYBOOK.md` — Comprar livros usados na Estante Virtual para ganhadores de entrega comunitária, um pedido por vez (Raffa paga).

## Uso

- Ler quando a tarefa for aprovar, rejeitar ou cancelar um livro; investigar estado de doação; registrar rastreio ou entrega; tratar exceção de envio; ou executar alguma transição de ciclo de vida.
- Para escolher pessoa ganhadora, triar solicitações ou montar shortlist, abrir `./winner-selection/PLAYBOOK.md`.
- Para cadastrar ou importar um livro novo, usar `../importers/INDEX.md`; depois que o livro existe, a decisão de aprová-lo ou conduzir sua doação pertence a esta família.
