import datetime
from aniversarios import gerar_aniversarios, encontrar_repetido

g = gerar_aniversarios(23)

print("Aniversários:", g)
print("Repetido:", encontrar_repetido(g))

print("Teste 1:", len(gerar_aniversarios(23)) == 23)

d = datetime.date

print("Teste 2:", encontrar_repetido([
    d(2001, 7, 29),
    d(2001, 3, 18),
    d(2001, 7, 29)
]) == d(2001, 7, 29))

print("Teste 3:", encontrar_repetido([]) is None)