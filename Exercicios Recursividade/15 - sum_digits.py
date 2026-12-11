#Escreva uma função recursiva que calcule a soma dos dígitos de um número inteiro positivo.
#Exemplo: sum_digits(123) deve retornar 6.

def sum_digits(a):
    if a < 10:
        return a
    else:
        ultimoNum = a%10
        resto = a//10
        return ultimoNum + sum_digits(resto) 

print(sum_digits(112)) 