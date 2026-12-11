#5. Crie uma função Quick Sort que ordene uma lista de números e retorne o número de comparações realizadas. 

def partition(lista, left, right):
    
    pivo = lista[right]
    i = left - 1

    for j in range(left, right):
        if lista[j] <= pivo:
            i += 1
            lista[i], lista[j] = lista[j], lista[i]
    lista[i+1], lista[right] = lista[right], lista[i+1]
    return i + 1

def quickSort(lista, left, right):
    if left < right:
        pi = partition(lista, left, right)
        quickSort(lista, left, pi - 1)
        quickSort(lista, pi + 1, right)
    return lista


lista = [5,9,6,4,2,3]
print(quickSort(lista, 0, len(lista)-1))