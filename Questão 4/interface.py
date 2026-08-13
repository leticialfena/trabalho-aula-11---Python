def exibir_cardapio(cardapio):
    print("=" * 40)
    print("LANCHONETE")
    print("=" * 40)

    for codigo, produto in cardapio.items():
        print(f"{codigo} - {produto['nome']} - R$ {produto['preco']:.2f}")

    print("0 - Sair")

def exibir_resumo(produto, quantidade, total):
    print()
    print(f"Produto: {produto['nome']}")
    print(f"Quantidade: {quantidade}")
    print(f"Total: R$ {total:.2f}\n")