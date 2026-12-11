#Crie uma função recursiva que determine se um vetor de números inteiros está ordenado de forma crescente.
#Exemplo: is_sorted([1, 2, 3, 4, 5]) deve retornar True; is_sorted([1, 3, 2, 4]) deve retornar False.

def is_sorted(vetor, index=0):
    if index == len(vetor)-1: 
        return True
    if vetor[index] < vetor[index+1]:
        return is_sorted(vetor, index+1)
    else: 
        return False
    
print(is_sorted([1, 2, 3, 4, 5]))
print(is_sorted([1, 3, 2, 4]))