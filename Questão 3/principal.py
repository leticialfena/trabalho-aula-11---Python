from dados import obter_produtos
from catalogo import listar_produtos, buscar_por_nome, calcular_valor_estoque

def executar():
    produtos = obter_produtos()

    while True:
        print("\n=== Catálogo de Produtos ===")
        print("1 - Listar produtos")
        print("2 - Buscar produto por nome")
        print("3 - Calcular valor total do estoque")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            listar_produtos(produtos)

        elif opcao == "2":
            termo = input("Digite parte do nome: ")
            resultados = buscar_por_nome(produtos, termo)
            if resultados:
                print("Produtos encontrados:")
                for p in resultados:
                    print(f"{p['id']} - {p['nome']} - R$ {p['preco']:.2f}")
            else:
                print("Nenhum produto encontrado.")

        elif opcao == "3":
            valor_total = calcular_valor_estoque(produtos)
            print(f"Valor total do estoque: R$ {valor_total:.2f}")

        elif opcao == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    executar()
