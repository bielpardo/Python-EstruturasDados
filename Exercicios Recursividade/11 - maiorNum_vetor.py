#Desenvolva uma função recursiva para encontrar o maior elemento em um vetor de números inteiros.
#Exemplo: Para V=[11, 2, 3, 14, 15], o maior elemento deve ser 15.

def maior_elemento(vetor):
    if len(vetor) == 1:
        return vetor[0]
    
    ultimoElemento = vetor[-1]

    maiorElemento = maior_elemento(vetor[:-1])

    if ultimoElemento < maiorElemento:
        return maiorElemento
    else:
        return ultimoElemento

V=[11, 2, 3, 14, 15]
print(maior_elemento(V))