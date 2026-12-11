class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[len(self.items)-1]

    def size(self):
        return len(self.items)

pilha=Stack()
repetir = "s"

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

