#Crie uma função recursiva para calcular o fatorial de um número inteiro não negativo N.
#Exemplo: factorial(5) deve retornar 120.

def fatorial(a):
    if a == 1:
        return 1 
    else:
        return a * fatorial(a-1)

print(fatorial(5))