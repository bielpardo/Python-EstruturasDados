#11. Crie uma função que remova todos os elementos duplicados de uma lista mantendo a ordem original dos elementos. 

def bubble_sort(lista):
    for i in range(len(lista)-1):
        for j in range(len(lista)-1):
            if lista[j] == lista[j+1]:
                lista.remove(lista[j])
                i = i-1
    print(lista)

lista = [1, 14, 12, 42, 2, -1, 1] 
bubble_sort(lista)