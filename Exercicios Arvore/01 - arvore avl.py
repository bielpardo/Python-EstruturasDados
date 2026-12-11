class Tnodo:
    def __init__(self, info):
        self.info = info
        self.filhoEsquerda = None
        self.filhoDireita = None
        self.altura = 1

    def altura(self, n):
        return n.altura if n else 0

    def fator(self):
        return self.altura(self.filhoEsquerda) - self.altura(self.filhoDireita)

    def rotacaoDireita(self):
        x = self.filhoEsquerda
        self.filhoEsquerda = x.filhoDireita
        x.filhoDireita = self
        self.atualizaAltura()
        x.atualizaAltura()
        return x

    def rotacaoEsquerda(self):
        y = self.filhoDireita
        self.filhoDireita = y.filhoEsquerda
        y.filhoEsquerda = self
        self.atualizaAltura()
        y.atualizaAltura()
        return y

    def atualizaAltura(self):
        self.altura = 1 + max(self.altura(self.filhoEsquerda), self.altura(self.filhoDireita))

    def balancear(self):
        self.atualizaAltura()
        fb = self.fator()
        if fb > 1:
            if self.filhoEsquerda and self.filhoEsquerda.fator() < 0:
                self.filhoEsquerda = self.filhoEsquerda.rotacaoEsquerda()
            return self.rotacaoDireita()
        if fb < -1:
            if self.filhoDireita and self.filhoDireita.fator() > 0:
                self.filhoDireita = self.filhoDireita.rotacaoDireita()
            return self.rotacaoEsquerda()
        return self

    def inserir(self, info):
        if info < self.info:
            self.filhoEsquerda = self.filhoEsquerda.inserir(info) if self.filhoEsquerda else Tnodo(info)
        else:
            self.filhoDireita = self.filhoDireita.inserir(info) if self.filhoDireita else Tnodo(info)
        return self.balancear()

    def menorValor(self):
        return self.filhoEsquerda.menorValor() if self.filhoEsquerda else self

    def remover(self, info):
        if info < self.info:
            if self.filhoEsquerda:
                self.filhoEsquerda = self.filhoEsquerda.remover(info)
        elif info > self.info:
            if self.filhoDireita:
                self.filhoDireita = self.filhoDireita.remover(info)
        else:
            if not self.filhoEsquerda:
                return self.filhoDireita
            elif not self.filhoDireita:
                return self.filhoEsquerda
            temp = self.filhoDireita.menorValor()
            self.info = temp.info
            self.filhoDireita = self.filhoDireita.remover(temp.info)
        return self.balancear()

    def emOrdem(self):
        if self.filhoEsquerda:
            self.filhoEsquerda.emOrdem()
        print(self.info, end=" ")
        if self.filhoDireita:
            self.filhoDireita.emOrdem()





# Exemplo de uso:
raiz = Tnodo(input("Informe o dado 1: "))
for i in range(4):
    raiz = raiz.inserir(input(f"Informe o dado {i+2}: "))

print("\nÁrvore em ordem:")
raiz.emOrdem()

raiz = raiz.remover(input("\n\nInforme o valor a remover: "))

print("\nÁrvore após remoção:")
raiz.emOrdem()
