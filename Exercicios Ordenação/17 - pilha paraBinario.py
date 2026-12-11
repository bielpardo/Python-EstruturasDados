#17. Crie uma função que converta um número decimal para binário usando uma pilha. 

class Pilha:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.isEmpty():
            return self.items.pop()

def decimal_para_binario(n):
    pilha = Pilha()
    
    while n > 0:
        pilha.push(n % 2)  
        n = n // 2  
    
    binario = ""
    while not pilha.isEmpty():
        binario += str(pilha.pop()) 
    
    return binario

numero_decimal = 13
numero_binario = decimal_para_binario(numero_decimal)
print(f"O número decimal {numero_decimal} em binário é {numero_binario}")
