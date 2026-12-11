#Pergunta Escreva uma função recursiva para calcular A elevado à potência B (A^B) utilizando multiplicações sucessivas.
#Exemplo: POWER(2, 3) deve retornar 8.

def potencia(a,b):
    if b == 0:
        return 1
    elif b == 1:
        return a
    else:
        return a * potencia(a,b-1) 
    
print(potencia(2,3))