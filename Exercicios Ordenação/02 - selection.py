#2. Crie uma função que utilize Selection Sort para ordenar uma lista de strings em ordem alfabética. 
def selection_sort(lista):
    n = len(lista)
    for i in range(n-1): 
        min_index = i
        for j in range(i, n):
            if lista[min_index] > lista[j]:
                min_index = j
        lista[i], lista[min_index] = lista[min_index], lista[i] 
    
    print(lista)

lista = ['A', 'G', 'B', 'C', 'Y', 'S']
selection_sort(lista)