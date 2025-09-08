# Domínio — Sistema de Pedidos e Estoque (rascunho)
- Entidades previstas: Produto, Pedido, ItemPedido, Cliente, MovimentoEstoque.
- Relacionamentos: Produto (1:N) ItemPedido; Pedido (1:N) ItemPedido; Produto (1:N) MovimentoEstoque.
- Regras (rascunho):
  1. Pedido só confirma se há estoque suficiente para todos os itens.
  2. Desconto por faixa: >=10 itens 5%; >=50 itens 10%; >=100 itens 15% (sujeito a ajuste).
  3. Movimentação de saída ao confirmar pedido; entrada em reposições/ajustes.