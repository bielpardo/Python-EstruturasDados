#12. Desenvolva uma função que encontre o segundo maior elemento em uma lista sem usar funções de ordenação. 

def segundo_maior(lista):
    max = lista[0]
    segundo = lista[1]

    for i in lista:
        if i >= max:
            segundo = max
            max = i
        if i > segundo and i < max:
            segundo = i
        
    print(segundo)

lista= [0,15,31,20]
segundo_maior(lista) 
