from calculos import calcular_media, verificar_situacao
from interface import exibir_cabecalho, exibir_resultado

def executar():
    exibir_cabecalho()

    nome = input("Nome do estudante: ")

    try:
        nota_1 = float(input("Primeira nota: "))
        nota_2 = float(input("Segunda nota: "))
    except ValueError:
        print("Notas inválidas (digite apenas números).")
        return

    if 0 <= nota_1 <= 100 and 0 <= nota_2 <= 100:
        media = calcular_media(nota_1, nota_2)
        situacao = verificar_situacao(media)
        exibir_resultado(nome, media, situacao)
    else:
        print(" Notas inválidas (devem estar entre 0 e 100).")

        
if __name__ == "__main__":
    executar()