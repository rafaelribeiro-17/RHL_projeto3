import datetime
import random

def gerar_aniversarios(n):

    inicio = datetime.date(2001, 1, 1)
    aniversarios = []

    for i in range(n):
        dias = random.randint(0, 364)
        data = inicio + datetime.timedelta(days=dias)
        aniversarios.append(data)

    return aniversarios


def encontrar_repetido(aniversarios):

    if len(aniversarios) == len(set(aniversarios)):
        return None

    for a, data_a in enumerate(aniversarios):
        for data_b in aniversarios[a + 1:]:
            if data_a == data_b:
                return data_a

    return None