#14. Crie uma função que mescle duas listas ordenadas em uma única lista ordenada. 
def mesclarLista(lista1, lista2):
    i, j = 0, 0  
    lista3 = []   

    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            lista3.append(lista1[i])
            i += 1  
        else:
            lista3.append(lista2[j])
            j += 1  


    print(lista3)

# Testando a função
lista1 = [1, 3, 5, 7, 9]
lista2 = [0, 2, 4, 6, 8]


mesclarLista(lista1, lista2)
