#De forma semelhante ao exercício anterior, implemente uma função recursiva que encontre o menor elemento em um vetor de números inteiros.
#Exemplo: Para V=[11, 2, 3, 14, 15], o menor elemento deve ser 2.

def menor_elemento(vetor):
    if len(vetor) == 1:
        return vetor[0]
    
    ultimoElemento = vetor[-1]

    menorElemento = menor_elemento(vetor[:-1])

    if ultimoElemento > menorElemento:
        return menorElemento
    else:
        return ultimoElemento

V=[11, 2, 3, 14, 15]
print(menor_elemento(V))