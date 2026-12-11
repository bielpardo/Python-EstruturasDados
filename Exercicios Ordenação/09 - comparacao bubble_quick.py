import random
import time

# Bubble Sort
def bubble_sort(lista):
    for i in range(len(lista)-1):
        for j in range(len(lista)-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    return lista

# Funções do Quick Sort
def partition(lista, low, high):
    pivo = lista[high]
    i = low - 1
    for j in range(low, high):
        if lista[j] < pivo:
            i += 1
            swap(lista, i, j)
    swap(lista, i + 1, high)
    return i + 1

def swap(lista, i, j):
    lista[i], lista[j] = lista[j], lista[i]

def quickSort(lista, low, high):
    if low < high:
        pi = partition(lista, low, high)
        quickSort(lista, low, pi - 1)
        quickSort(lista, pi + 1, high)

# Função para medir o tempo de execução
def medir_tempo(algoritmo, lista):
    start_time = time.time()
    algoritmo(lista)
    end_time = time.time()
    return end_time - start_time

if __name__ == "__main__":
    lista = [random.randint(1, 10000) for _ in range(1000)]

    lista_bubble = lista[:]
    lista_quick = lista[:]

    tempo_bubble = medir_tempo(bubble_sort, lista_bubble)
    print(f"Tempo de execução do Bubble Sort: {tempo_bubble:.6f} segundos")

    tempo_quick = medir_tempo(lambda l: quickSort(l, 0, len(l)-1), lista_quick)
    print(f"Tempo de execução do Quick Sort: {tempo_quick:.6f} segundos")
