class NoTrie:
    def __init__(self):
        self.filhos = {}
        self.fim_palavra = False

class Trie:
    def __init__(self):
        self.raiz = NoTrie()

    def inserir(self, palavra):
        no = self.raiz
        for letra in palavra:
            if letra not in no.filhos:
                no.filhos[letra] = NoTrie()
            no = no.filhos[letra]
        no.fim_palavra = True

    def buscar(self, palavra):
        no = self.raiz
        for letra in palavra:
            if letra not in no.filhos:
                return False
            no = no.filhos[letra]
        return no.fim_palavra

    def remover(self, palavra):
        def remover_rec(no, palavra, profundidade=0):
            if profundidade == len(palavra):
                if not no.fim_palavra:
                    return False
                no.fim_palavra = False
                return len(no.filhos) == 0
            letra = palavra[profundidade]
            if letra not in no.filhos:
                return False
            apagar = remover_rec(no.filhos[letra], palavra, profundidade + 1)
            if apagar:
                del no.filhos[letra]
                return len(no.filhos) == 0 and not no.fim_palavra
            return False
        remover_rec(self.raiz, palavra)

    def autocompletar(self, prefixo):
        def percorrer(no, prefixo, resultados):
            if no.fim_palavra:
                resultados.append(prefixo)
            for letra, prox in no.filhos.items():
                percorrer(prox, prefixo + letra, resultados)

        no = self.raiz
        for letra in prefixo:
            if letra not in no.filhos:
                return []
            no = no.filhos[letra]

        resultados = []
        percorrer(no, prefixo, resultados)
        return resultados


# Exemplo de uso:
trie = Trie()
trie.inserir("casa")
trie.inserir("carro")
trie.inserir("carteira")
trie.inserir("cachorro")
trie.inserir("cadeira")

print("Buscar 'casa':", trie.buscar("casa"))
print("Buscar 'car':", trie.buscar("car"))
print("Autocompletar 'car':", trie.autocompletar("car"))

trie.remover("carro")
print("Autocompletar 'car' após remover 'carro':", trie.autocompletar("car"))
