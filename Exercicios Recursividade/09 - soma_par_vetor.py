#Adapte o exercício anterior para somar apenas os elementos pares de um vetor de números inteiros, utilizando recursividade.
#Exemplo: Para V=[11, 2, 3, 14, 15], a soma dos pares deve ser 16.
"""
def soma_vetor(vetor):
    if len(vetor) == 1:
        if vetor[0]%2 == 0:
            return vetor[0]
        else: 
            return 0
    else:
        if vetor[-1]%2 == 0:
            return vetor[-1] + soma_vetor(vetor[:-1])
        else:
            return soma_vetor(vetor[:-1])
"""

def soma_vetor(vetor):
    if len(vetor) == 0:
        return 0

    ultimoNum = vetor[-1]

    if ultimoNum%2 == 0:
        soma = ultimoNum
    else:
        soma = 0

    return soma + soma_vetor(vetor[:-1])
    
vetor = [11, 2, 3, 14, 15]
print(soma_vetor(vetor))