#08. Crie uma versão do Insertion Sort que ordene três listas pelo segundo elemento de cada lista. 

def insertion_sort_segundo(lista):
    # Percorre a partir do segundo elemento
    for i in range(1, len(lista)):
        chave = lista[i]   # guarda a sublista atual
        j = i - 1
        # compara pelo segundo elemento da sublista
        while j >= 0 and lista[j][1] > chave[1]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave
    return lista


# Exemplo de uso:
listas = [[1, 9], [2, 3], [3, 7]]
print("Original:", listas)
print("Ordenado:", insertion_sort_segundo(listas))
