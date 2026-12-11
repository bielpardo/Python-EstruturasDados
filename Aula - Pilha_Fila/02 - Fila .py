class Queue:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def enqueue(self, item):
        self.items.insert(0,item)

    def dequeue(self):
        return self.items.pop()

    def size(self):
        return len(self.items)

lista = Queue()
repetir = "s"
contato = []
while repetir == "s":
    escolha = input("\n1-Inserir\n2-Próximo contato\n3-Sair\n\nInsira:")

    if(escolha == "1"):
        contato = input("Insira o nome: ")
        contato = input("Insira o cpf: ")
        lista.enqueue(contato)

    elif(escolha == "2"):
        if(lista.isEmpty()):
            print("Lista vazia")
        else:
            listaRemovida = lista.dequeue()
            print(listaRemovida[0])
    
    else: 
        repetir = "n"