#Desenvolva uma função recursiva para calcular o Máximo Divisor Comum (MDC) de dois números inteiros A e B, utilizando o algoritmo de Euclides.
#Exemplo: gcd(48, 18) deve retornar 6.

def mdc(a,b):
    if b == 0:
        return a
    else:
        return mdc(b, a %b)

print(mdc(48, 18))