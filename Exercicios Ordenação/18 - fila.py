class Fila:
    def __init__(self):
        self.items = []

    def is_Empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)  

    def dequeue(self): 
        return self.items.pop(0)  

fila = Fila()

# Adicionando itens na fila
fila.enqueue(10)
fila.enqueue(20)
fila.enqueue(30)

print(fila.items)

fila.dequeue()

print(fila.items)
