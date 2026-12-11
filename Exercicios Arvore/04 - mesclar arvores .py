class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

def inserir(raiz, valor):
    if not raiz:
        return No(valor)
    if valor < raiz.valor:
        raiz.esq = inserir(raiz.esq, valor)
    else:
        raiz.dir = inserir(raiz.dir, valor)
    return raiz

def emOrdem(raiz, lista):
    if raiz:
        emOrdem(raiz.esq, lista)
        lista.append(raiz.valor)
        emOrdem(raiz.dir, lista)

def mergeListas(lista1, lista2):
    i = j = 0
    result = []
    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            result.append(lista1[i]); i += 1
        else:
            result.append(lista2[j]); j += 1
    result.extend(lista1[i:])
    result.extend(lista2[j:])
    return result

def construirBalanceada(lista):
    if not lista:
        return None
    meio = len(lista) // 2
    raiz = No(lista[meio])
    raiz.esq = construirBalanceada(lista[:meio])
    raiz.dir = construirBalanceada(lista[meio+1:])
    return raiz

def imprimirInOrdem(raiz):
    if raiz:
        imprimirInOrdem(raiz.esq)
        print(raiz.valor, end=' ')
        imprimirInOrdem(raiz.dir)






# Exemplo de uso
raiz1 = None
for v in [1, 3, 5, 7]:
    raiz1 = inserir(raiz1, v)

raiz2 = None
for v in [2, 4, 6, 8, 10]:
    raiz2 = inserir(raiz2, v)

lista1, lista2 = [], []
emOrdem(raiz1, lista1)
emOrdem(raiz2, lista2)

listaFinal = mergeListas(lista1, lista2)
novaRaiz = construirBalanceada(listaFinal)

print("Árvore resultante (em ordem):")
imprimirInOrdem(novaRaiz)
print()
