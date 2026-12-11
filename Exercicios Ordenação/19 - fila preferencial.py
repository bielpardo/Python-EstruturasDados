#19. Use uma fila para simular um sistema de atendimento com prioridades (fila normal e fila prioritária)
from collections import deque

def simular_atendimento(clientes):
    """
    Simula o atendimento usando uma fila com prioridades.
    Clientes com prioridade são atendidos primeiro.
    """
    fila = deque(sorted(clientes, key=lambda x: not x[1]))

    while fila:
        cliente, prioritario = fila.popleft()
        tipo = "PRIORITÁRIA" if prioritario else "NORMAL"
        print(f"Atendendo {cliente} da fila {tipo}.")

# Exemplo de uso
clientes = [
    ("Maria", True),
    ("João", False),
    ("Ana", True),
    ("Carlos", False),
    ("Pedro", True)
]

simular_atendimento(clientes)