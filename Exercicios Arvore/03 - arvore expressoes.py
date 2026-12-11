class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

def ehOperador(c):
    return c in ['+', '-', '*', '/']

def construirArvore(posfixa):
    pilha = []
    for token in posfixa:
        if not ehOperador(token):
            pilha.append(No(token))
        else:
            no = No(token)
            no.dir = pilha.pop()
            no.esq = pilha.pop()
            pilha.append(no)
    return pilha[-1]

def avaliar(no):
    if no is None:
        return 0
    if not ehOperador(no.valor):
        return float(no.valor)
    esq = avaliar(no.esq)
    dir = avaliar(no.dir)
    if no.valor == '+': return esq + dir
    if no.valor == '-': return esq - dir
    if no.valor == '*': return esq * dir
    if no.valor == '/': return esq / dir

def simplificar(no):
    if no is None or not ehOperador(no.valor):
        return no
    no.esq = simplificar(no.esq)
    no.dir = simplificar(no.dir)

    if no.valor == '+':
        if no.esq.valor == '0': return no.dir
        if no.dir.valor == '0': return no.esq
    elif no.valor == '*':
        if no.esq.valor == '1': return no.dir
        if no.dir.valor == '1': return no.esq
        if no.esq.valor == '0' or no.dir.valor == '0': return No('0')
    return no

def infixaParaPosfixa(expressao):
    prec = {'+':1, '-':1, '*':2, '/':2}
    pilha = []
    saida = []
    tokens = expressao.split()
    for token in tokens:
        if token.isnumeric():
            saida.append(token)
        elif ehOperador(token):
            while pilha and prec.get(pilha[-1], 0) >= prec[token]:
                saida.append(pilha.pop())
            pilha.append(token)
        elif token == '(':
            pilha.append(token)
        elif token == ')':
            while pilha and pilha[-1] != '(':
                saida.append(pilha.pop())
            pilha.pop()
    while pilha:
        saida.append(pilha.pop())
    return saida

def imprimirInOrdem(no):
    if no is not None:
        if ehOperador(no.valor): print("(", end="")
        imprimirInOrdem(no.esq)
        print(no.valor, end=" ")
        imprimirInOrdem(no.dir)
        if ehOperador(no.valor): print(")", end="")






# Exemplo de uso:
expressao = "3 + 4 * ( 2 - 1 )"
posfixa = infixaParaPosfixa(expressao)
raiz = construirArvore(posfixa)

print("Expressão original:", expressao)
print("Avaliação:", avaliar(raiz))

print("\nExpressão simplificada:", end=" ")
raiz_simplificada = simplificar(raiz)
imprimirInOrdem(raiz_simplificada)
print()
