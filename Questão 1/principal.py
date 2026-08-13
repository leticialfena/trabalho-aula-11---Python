from operacoes import somar, subtrair, multiplicar, dividir

def executar():
    print("=== Calculadora Simples ===")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")

    opcao = input("Escolha uma opção: ")

    try:
        numero_1 = float(input("Digite o primeiro número: "))
        numero_2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Entrada inválida. Digite apenas números.")
        return

    if opcao == "1":
        resultado = somar(numero_1, numero_2)
        print(f"Resultado: {resultado}")
    elif opcao == "2":
        resultado = subtrair(numero_1, numero_2)
        print(f"Resultado: {resultado}")
    elif opcao == "3":
        resultado = multiplicar(numero_1, numero_2)
        print(f"Resultado: {resultado}")
    elif opcao == "4":
        resultado = dividir(numero_1, numero_2)
        if resultado is None:
            print(" Não é possível dividir por zero.")
        else:
            print(f"Resultado: {resultado}")
    else:
        print(" Opção inválida.")

if __name__ == "__main__":
    executar()
