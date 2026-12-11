#Crie uma função recursiva que determine se um número inteiro A é múltiplo de outro número inteiro B.
#Exemplo1: is_multiple(16, 4) deve retornar True; 
#Exemplo2: is_multiple(17, 4) deve retornar False.

def is_multiple(a, b):
    if a < b:
        if a == 0:
            return True
        else:
            return False
    else: 
        return is_multiple(a-b, b)
    
print(is_multiple(16,4))
print(is_multiple(17,4))