
# Importar configurações do config.py
from config import MIN_PESSOAS, MAX_PESSOAS, MESES


def pedir_quantidade():
    """Pede e valida o número de pessoas."""

    while True:
        try:
            quantidade = int(
                input("Quantas pessoas tem o grupo? (1 a 100): ")
            )

            if MIN_PESSOAS <= quantidade <= MAX_PESSOAS:
                return quantidade

            print("Erro! Escolha um número entre 1 e 100.")

        except ValueError:
            print("Erro! Introduza apenas números inteiros.")


def mostrar_data(dia, mes):
    """Mostra a data no formato 29 Jul."""

    nome_mes = MESES[mes - 1]

    return f"{dia} {nome_mes}"
