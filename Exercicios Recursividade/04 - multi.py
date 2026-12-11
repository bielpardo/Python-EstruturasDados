#Implemente a função recursiva de multiplicação de dois inteiros A por B (A * B) utilizando somas sucessivas.
#Exemplo: MULT(4, 5) deve retornar 20.

def multi(a, b):
    if b == 0:
        return 0
    elif b == 1:
        return a
    else:
        return a + multi(a,b-1)
    
print(multi(4,5))