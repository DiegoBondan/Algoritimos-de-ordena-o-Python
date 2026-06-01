import random

def beadsort(lista):
    if not lista:
        return []

    valor_maximo = max(lista)
    total = len(lista)

    matriz = []
    for num in lista:
        linha = [1] * num + [0] * (valor_maximo - num)
        matriz.append(linha)

    for col in range(valor_maximo):
        soma = 0
        for lin in range(total):
            soma += matriz[lin][col]
            matriz[lin][col] = 0

        for lin in range(total - soma, total):
            matriz[lin][col] = 1    

    for i in range(total):
        lista[i] = sum(matriz[i])

    return lista


tamanho = 10
lista = [random.randint(1, 20) for _ in range(tamanho)]

print("Lista original:", lista)

ordenada = beadsort(lista.copy())

print("Lista ordenada: ", ordenada)

