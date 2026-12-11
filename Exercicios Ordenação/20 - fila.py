#20. Implemente uma fila circular com tamanho fixo que sobrescreva elementos antigos quando cheia. 

class FilaCircularCompacta:
    def __init__(self, tamanho_max):
        self.tamanho_max = tamanho_max
        self.fila = [None] * tamanho_max
        self.cursor = 0
    
    def enfileirar(self, item):
        self.fila[self.cursor] = item
        self.cursor = (self.cursor + 1) % self.tamanho_max
        print(f"Enfileirado: {item}. Fila: {self.fila}")

    def desenfileirar(self):
        item = self.fila[self.cursor]
        print(f"Desenfileirando (lógico): {item}")
        return item
        
# Exemplo de uso
tamanho_da_fila = 5
fila = FilaCircularCompacta(tamanho_da_fila)

print("\n--- Sobrescrevendo itens ---")
fila.enfileirar(6)
fila.enfileirar(7)
fila.enfileirar(7)
fila.enfileirar(7)
fila.enfileirar(8)
fila.enfileirar(9)