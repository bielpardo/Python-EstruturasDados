#13. Implemente uma função que inverta uma lista. 
def inverter(lista):
    n = len(lista)
    for i in range(n//2):
        lista[i], lista[n-1-i] = lista[n-1-i] , lista[i]
        print(lista)

lista = [1, 2, 5, 3, 4]
inverter(lista)