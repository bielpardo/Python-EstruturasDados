#10. Implemente o Merge Sort iterativo para ordenar uma lista de números. 

def merge_sort_iterativo(lista):
    n = len(lista)
    tamanho = 1 
    
    while tamanho < n:
        for inicio in range(0, n, 2 * tamanho):
            meio = min(inicio + tamanho, n)
            fim = min(inicio + 2 * tamanho, n)
            lista[inicio:fim] = merge(lista[inicio:meio], lista[meio:fim])
        tamanho *= 2
    return lista


def merge(esquerda, direita):
    resultado = []
    i = j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado

lista = [38, 27, 43, 3, 9, 82, 10]
print("Lista ordenada:", merge_sort_iterativo(lista))
