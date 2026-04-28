def calcular_estatisticas(lista):
    """
    Calcula a soma, média, maior e menor valor de uma lista de números.
    """
    soma = sum(lista)
    media = soma / len(lista)
    maior = max(lista)
    menor = min(lista)
    return soma, media, maior, menor

numeros = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
soma, media, maior, menor = calcular_estatisticas(numeros)

print("Total:", soma)
print("Média:", media)
print("Maior:", maior)
print("Menor:", menor)