#Desenvolva uma função recursiva que calcule o resto da divisão inteira de A por B (A % B), também utilizando subtrações sucessivas.
#Exemplo: MOD(18, 4) deve retornar 2

def divisao(a,b):
    if b == 0:
        return "Nenhum número é divisível por 0."
    elif a < b:
        return a
    else:
        return divisao(a-b,b)

print(divisao(18,4))