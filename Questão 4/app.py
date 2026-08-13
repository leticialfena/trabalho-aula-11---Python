from cardapio import CARDAPIO, buscar_produto, calcular_total
from interface import exibir_cardapio, exibir_resumo

def executar():
    while True:
        exibir_cardapio(CARDAPIO)
        try:
            codigo = int(input("Digite o código do produto: "))
        except ValueError:
            print("Código inválido.\n")
            continue

        if codigo == 0:
            print("Programa encerrado.")
            break

        produto = buscar_produto(codigo)

        if produto is None:
            print("Produto não encontrado.\n")
            continue

        try:
            quantidade = int(input("Digite a quantidade: "))
        except ValueError:
            print("Quantidade inválida.\n")
            continue

        if quantidade <= 0:
            print("Quantidade inválida.\n")
            continue

        total = calcular_total(produto["preco"], quantidade)
        exibir_resumo(produto, quantidade, total)
