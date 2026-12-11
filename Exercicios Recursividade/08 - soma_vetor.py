#Implemente uma função recursiva que calcule a soma de todos os elementos de um vetor de números inteiros.
#Exemplo: Para V=[11, 2, 3, 14, 15], a soma deve ser 45.

def soma_vetor(vetor):
    if len(vetor) == 1:
        return vetor[0]
    else:
        return vetor[-1] + soma_vetor(vetor[:-1])


vetor = [11, 2, 3, 14, 15]
print(soma_vetor(vetor))