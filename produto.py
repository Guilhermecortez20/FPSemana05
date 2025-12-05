import argparse


class Produto:
    def __init__(self, nome, preco, quantidade):
        """Inicializa os atributos da classe."""
        self.nome = nome
        self.preco = float(preco)
        self.quantidade = int(quantidade)

    def adicionar_stock(self, quantidade):
        """
        Adiciona a quantidade informada ao stock do produto.
        Se a operação for bem-sucedida, imprime 1;
        caso contrário, imprime 0.
        """
        if quantidade > 0:
            self.quantidade += quantidade
            print(1)
        else:
            print(0)

    def vender(self, quantidade):
        """
        Subtrai a quantidade informada ao stock do produto,
        se estiver disponível.
        Se a operação for bem-sucedida, imprime 1;
        caso contrário, imprime 0.
        """
        if 0 < quantidade <= self.quantidade:
            self.quantidade -= quantidade
            print(1)
        else:
            print(0)

    def exibir_info(self):
        """
        Imprime no formato:
        [nome] [preco]
        [quantidade]
        """
        print(f"{self.nome} {self.preco}")
        print(self.quantidade)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerir um Produto")
    parser.add_argument(
        "-A",
        "--acao",
        required=True,
        choices=["adicionar", "vender", "info"],
        help="Ação a Executar",
    )
    parser.add_argument(
        "-Q", "--quantidade", type=int, help="Quantidade Para Adicionar ou Vender"
    )
    args = parser.parse_args()

    produto = Produto("Teclado", 49.90, 10)

    if args.acao == "adicionar":
        if args.quantidade is None:
            print("É Necessário Fornecer a Quantidade Para Adicionar.")
        else:
            produto.adicionar_stock(args.quantidade)
    elif args.acao == "vender":
        if args.quantidade is None:
            print("É Necessário Fornecer a Quantidade Para Vender.")
        else:
            produto.vender(args.quantidade)
    elif args.acao == "info":
        produto.exibir_info()
