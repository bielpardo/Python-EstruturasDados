#16. Use uma pilha para verificar se uma expressão com parênteses está balanceada. 
class Pilha:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

def verificar_balanceamento(expressao):
    pilha = Pilha()
    map = {')': '(', '}': '{', ']': '['}

    for i in expressao:
        if i in map.values():  # Se for um parêntese de abertura
            pilha.push(i)
        elif i in map.keys():  # Se for um parêntese de fechamento
            if pilha.isEmpty() or pilha.pop() != map[i]:
                return False
            
    print(pilha.isEmpty())

expressao = "93(){[][]"
verificar_balanceamento(expressao)



    
