import random

def quickselect(lista, k):
    if len(lista) == 1:
        return lista[0]

    pivo = lista[0]

    menor = [x for x in lista if x < pivo]
    igual = [x for x in lista if x == pivo]
    maior = [x for x in lista if x > pivo]

    if k < len(menor):
        return quickselect(menor, k)
    
    elif k < len(menor) + len(igual):
        return pivo
    
    else:
        return quickselect(maior, k - len(menor) - len(igual))


tamanho = 10
lista = [random.randint(1, 100) for _ in range(tamanho)]

print("Lista Aleatória:", lista)

ordenada = sorted(lista)
print("Lista ordenada:", ordenada)

k = 2

resultado = quickselect(lista, k)

print(f"{k+1}Terceiro menor elemento: ", resultado)

