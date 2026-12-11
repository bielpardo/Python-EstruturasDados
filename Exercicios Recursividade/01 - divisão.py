#Implemente uma função recursiva que realize a divisão inteira de dois números A por B (A / B) usando subtrações sucessivas.
#Exemplo: DIV(18, 4) deve retornar 4.

def divisao(a,b):
    if b == 0:
        return "Nenhum número é divisível por 0."
    elif a < b:
        return 0
    else:
        return 1 + divisao(a-b,b)

print(divisao(18,4))