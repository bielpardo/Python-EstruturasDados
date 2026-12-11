#Desenvolva uma função recursiva que inverta uma string de texto.
#Exemplo: reverse_string("TudoBem") deve retornar "meBoduT".
""""
def reverse_String(String, quantCaracteres):
    if quantCaracteres == 0:
        return String[0]
    return  String[quantCaracteres] + reverse_String(String, quantCaracteres-1)


String = "TudoBem"
print(reverse_String(String, len(String)-1))
"""

# Outro método
def reverse_String(String):
    if len(String) == 0:
        return String
    else:
        return String[-1] + reverse_String(String[:-1])
    
String = "TudoBem"
print(reverse_String(String))
