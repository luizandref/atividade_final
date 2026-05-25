from typing import List
from domain.cliente import Cliente
from domain.produto import Produto


class Pedido:
    """Representa um pedido realizado por um cliente.

    O código do pedido é gerado automaticamente via sequencial estático.

    Attributes:
        cliente: Cliente que realizou o pedido.
        qtd_max_produtos: Limite máximo de produtos que o pedido pode conter.
        listaProdutos: Lista dos produtos adicionados ao pedido.
        esta_entregue: Indica se o pedido foi finalizado/entregue.
    """

    _seq = 1

    def __init__(
        self,
        cliente: Cliente,
        qtd_max_produtos: int,
        cpf_cliente: str | None = None,
    ):
        """Inicializa um novo pedido."""

        self._codigo = Pedido._seq
        Pedido._seq += 1

        self.cliente = cliente
        self.cpf_cliente = cpf_cliente if cpf_cliente is not None else cliente.cpf
        self.qtd_max_produtos = int(qtd_max_produtos)
        self.listaProdutos: List[Produto] = []
        self.itens = []
        self.esta_entregue: bool = False
        self.estaEntregue = False
        self.esta_cancelado: bool = False
        self.prioritario = False
        self.observacao: str = ""

        if self.qtd_max_produtos <= 0:
            raise ValueError("Quantidade máxima deve ser maior que zero")

    @property
    def codigo(self) -> int:
        """Código único e imutável do pedido."""
        return self._codigo

    def adicionar_produto(self, produto: Produto) -> bool:
        """Adiciona um produto ao pedido."""

        if len(self.listaProdutos) >= self.qtd_max_produtos:
            return False

        self.listaProdutos.append(produto)

        return True

    def finalizar(self) -> float:
        """Finaliza o pedido."""

        self.esta_entregue = True
        self.estaEntregue = True

        total = 0.0

        for p in self.listaProdutos:
            total += p.preco_final()

        return float(total)

    def adicionar_observacao(self, observacao: str) -> bool:
        """Registra ou substitui a observação do pedido."""

        if self.esta_entregue:
            return False

        if observacao is None:
            return False

        observacao = observacao.strip()

        if observacao == "":
            return False

        if len(observacao) > 200:
            return False

        self.observacao = observacao

        return True

    def cancelar(self) -> bool:

        if self.esta_entregue:
            return False

        if self.esta_cancelado:
            return False

        self.esta_cancelado = True

        return True

    def total_se_finalizado(self) -> float:
        """Retorna o total do pedido apenas se já estiver finalizado."""

        if not self.esta_entregue:
            return 0.0

        total = 0.0

        for p in self.listaProdutos:
            total += p.preco_final()

        return float(total)

    def tornar_prioritario(self) -> bool:

        if self.estaEntregue:
            return False

        if self.esta_cancelado:
            return False

        self.prioritario = True

        return True