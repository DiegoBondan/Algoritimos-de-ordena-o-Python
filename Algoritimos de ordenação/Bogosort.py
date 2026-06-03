import random
import time

def is_sorted(lista):
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True

def bogosort(lista):
    tentativas = 0
    while not is_sorted(lista):
        random.shuffle(lista)
        tentativas += 1
    return lista, tentativas


# Lista aleatória com 10 números
lista = random.sample(range(1, 100), 11)

print("Lista original:", lista)

inicio = time.time()
resultado, tentativas = bogosort(lista.copy())
fim = time.time()

print("Lista ordenada:", resultado)
print("Número de tentativas:", tentativas)
print(f"Tempo de execução: {fim - inicio:.1f} segundos")
