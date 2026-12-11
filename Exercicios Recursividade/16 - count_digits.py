#Crie uma função recursiva para contar quantos dígitos tem um número inteiro positivo.
#Exemplo: count_digits(12345) deve retornar 5.

def count_digits(num):
    if num < 10:
        return 1
    else:
        return 1 + count_digits(num//10)

print(count_digits(12345))
