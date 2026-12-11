#Desenvolva uma função recursiva para realizar uma busca binária em um vetor de números inteiros ordenado, procurando por um elemento específico.
#Exemplo: Para V=[2, 5, 8, 12, 16, 23, 38, 56, 72, 91] e buscando 23, deve retornar o índice 5.
"""
def busca(v, num):
    if len(v) == 0:
        return "Não encontrado"
    if v[-1] == num:
        return len(v)-1
    else:
        return busca(v[:-1], num)
"""

def buscar(v, num, inicio=0, fim=None):
    if fim == None:
        fim = len(v) -1

    if inicio>fim:
        return "Não encontrada"
    
    meio = (inicio+fim)//2

    if v[meio] == num:
        return meio
    elif v[meio] < num:
        return buscar(v, num, inicio, fim-meio)
    else:
        return buscar(v, num, inicio+meio, fim)

V=[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(buscar(V, 23))