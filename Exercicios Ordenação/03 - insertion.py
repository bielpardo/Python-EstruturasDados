#3. Desenvolva o algoritmo Insertion Sort para ordenar uma lista de números decimais. 

def insertion_sort(lista):
    n = len(lista)
    for i in range(1, n):
        chave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave

# Exemplo de uso
lista = [5, 2, 8, 12, 1, 7]
insertion_sort(lista)
print(lista)  # Output: [1, 2, 5, 7, 8, 12]
