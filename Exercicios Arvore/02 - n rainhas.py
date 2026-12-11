class Nodo:
    def __init__(self, tabuleiro, linha=0):
        self.tabuleiro = tabuleiro
        self.linha = linha
        self.filhos = []

def pode_colocar(tab, linha, col):
    for i in range(linha):
        if tab[i] == col or abs(tab[i] - col) == abs(i - linha):
            return False
    return True

def gerar_arvore(n, nodo):
    if nodo.linha == n:
        print(nodo.tabuleiro)
        return 1

    total = 0
    for col in range(n):
        if pode_colocar(nodo.tabuleiro, nodo.linha, col):
            novo_tab = nodo.tabuleiro + [col]
            filho = Nodo(novo_tab, nodo.linha + 1)
            nodo.filhos.append(filho)
            total += gerar_arvore(n, filho)
    return total


# Exemplo de uso:
n = int(input("Informe o número de rainhas: "))
raiz = Nodo([])
total = gerar_arvore(n, raiz)
print(f"\nTotal de soluções: {total}")
