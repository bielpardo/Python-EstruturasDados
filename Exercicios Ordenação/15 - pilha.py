#15. Implemente uma classe Pilha com os métodos push, pop, e is_Empty.

class Pilha:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

pilha = Pilha()
print(pilha.isEmpty())

pilha.push(10)
pilha.push(15)
print(pilha.items)

print(pilha.pop())
print(pilha.items)

"""
while repetir == "s":
    escolha = input("1-Inserir tarefa\n2-Visualizar próxima tarefa\n\nO que deseja fazer: ")

    if(escolha == "1"):
        acao = input("Insira uma ação: ")
        pilha.push(acao)

    elif(escolha == "2"):
        if(pilha.isEmpty()):
            print("Pilha vazia")
        else:
            print(pilha.peek())
    
    else: 
        print("Inválido")
"""
