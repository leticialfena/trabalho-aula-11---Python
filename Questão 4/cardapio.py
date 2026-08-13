CARDAPIO = {
    1: {"nome": "Hambúrguer", "preco": 18.00},
    2: {"nome": "Batata frita", "preco": 10.00},
    3: {"nome": "Refrigerante", "preco": 6.00}
}

def buscar_produto(codigo):
    return CARDAPIO.get(codigo)

def calcular_total(preco, quantidade):
    return preco * quantidade
