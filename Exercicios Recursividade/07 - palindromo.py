#Crie uma função recursiva que determine se uma determinada string é um palíndromo.
#Exemplo: is_palindrome("arara") deve retornar True; is_palindrome("hello") deve retornar False.

def is_palindrome(String):
    if len(String) <= 1:
        return True
    elif String[0] == String[-1]:
        return is_palindrome(String[1:-1])
    else:
        return False
    
String = "arara"
String2 = "hello"
print(is_palindrome(String))
print(is_palindrome(String2))
