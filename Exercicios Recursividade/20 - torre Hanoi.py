#Simule o clássico problema da Torre de Hanói para N discos. A função recursiva deve imprimir os passos necessários para mover os discos.
#Exemplo: Para N=3, a função deve imprimir os passos.

def torre_de_hanoi(n, origem, destino, auxiliar):
    if n == 1:
        print(f"Mova o disco 1 de {origem} para {destino}")
    else:
        torre_de_hanoi(n - 1, origem, auxiliar, destino)
        print(f"Mova o disco {n} de {origem} para {destino}")
        torre_de_hanoi(n - 1, auxiliar, destino, origem)

N = 3
torre_de_hanoi(N, "A", "C", "B")
