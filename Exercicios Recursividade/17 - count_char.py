#Implemente uma função recursiva que conte o número de vezes que um determinado caractere aparece em uma string.
#Exemplo: count_char("banana", 'a') deve retornar 3.

def count_char(string, char):
    if len(string) < 1:
        return 0
    else:
        if char == string[-1]:
            return 1 + count_char(string[:-1], char)
        else:
            return count_char(string[:-1], char)
    
string = "banana"
print(count_char(string, "a"))