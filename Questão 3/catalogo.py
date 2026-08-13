def listar_produtos(produtos):
    print("Produtos disponíveis:")
    for p in produtos:
        print(f"{p['id']} - {p['nome']} - R$ {p['preco']:.2f} - Estoque: {p['estoque']}")

def buscar_por_nome(produtos, termo):
    termo = termo.lower()
    encontrados = [p for p in produtos if termo in p['nome'].lower()]
    return encontrados

def calcular_valor_estoque(produtos):
    return sum(p['preco'] * p['estoque'] for p in produtos)