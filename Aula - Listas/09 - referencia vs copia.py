L = [2, 4, 6, 8 ,10]
V = L
print(V)
V[0] = 15
print(V)
print(L)
print(id(L))
print(id(V))
C = L.copy()
print(id(C))
C[0] = 2
print(C)
print(L)
