#7. Implemente o Selection Sort que encontre tanto o menor quanto o maior elemento em cada iteração. 

def selection_sort(lista):
    n = len(lista)

    for i in range(n//2): 
        min_index = i
        max_index = i

        for j in range(i, n-i):
            if lista[min_index] > lista[j]:
                min_index = j
            if lista[max_index] < lista[j]:
                max_index = j

        lista[i], lista[min_index] = lista[min_index], lista[i] 

        if max_index == i:
            max_index = min_index
            
        lista[max_index], lista[n-i-1] = lista[n-i-1], lista[max_index]
    
    print(lista)

lista = ['A', 'G', 'B', 'C', 'Y', 'S']
selection_sort(lista)