def calcular_media(nota_1, nota_2):
    return (nota_1 + nota_2) / 2

def verificar_situacao(media):
    if media >= 60:
        return "Aprovado"
    elif media >= 40:
        return "Recuperação"
    else:
        return "Reprovado"