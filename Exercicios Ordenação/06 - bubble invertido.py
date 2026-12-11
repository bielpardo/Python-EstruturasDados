#6. Modifique o Bubble Sort para ordenar uma lista em ordem decrescente e conte o número de trocas realizadas. 

def bubble_sort(lista):
    numTrocas = 0

    for i in range(len(lista)-1):
        for j in range(len(lista)-1):
            if lista[j] < lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
                numTrocas += 1
    print(lista)
    print("Foram efetuadas ", numTrocas, " trocas")

lista = [1, 14, 12, 42, 2, -1] 
bubble_sort(lista)
            

