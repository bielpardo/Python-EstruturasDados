#1. Implemente o algoritmo Bubble Sort para ordenar uma lista de números inteiros em ordem crescente.
def bubble_sort(lista):
    for i in range(len(lista)-1):
        for j in range(len(lista)-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    print(lista)

lista = [1, 14, 12, 42, 2, -1] 
bubble_sort(lista)
            

