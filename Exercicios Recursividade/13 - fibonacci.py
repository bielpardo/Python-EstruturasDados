#Implemente uma função recursiva que retorne o N-ésimo termo da sequência de Fibonacci.
#Exemplo: fibonacci(6) deve retornar 8.

def fibonacci(a):
    if a <= 1:
        return a 
    return fibonacci(a-1) + fibonacci(a-2)

print(fibonacci(6))