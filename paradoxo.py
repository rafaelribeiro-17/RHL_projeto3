from config import NUM_SIMULACOES
from entrada import pedir_quantidade, formatar_lista
from aniversarios import gerar_aniversarios, encontrar_repetido
from simulacao import simular, probabilidade


def main():
    print('Paradoxo do Aniversário')
    print('Quantas pessoas tem o grupo? (máximo 100)')
    n = pedir_quantidade()

    exemplo = gerar_aniversarios(n)
    print('Aqui estão', n, 'aniversários:')
    print(formatar_lista(exemplo))

    repetido = encontrar_repetido(exemplo)
    if repetido is None:
        print('Nesta simulação, ninguém faz anos no mesmo dia.')
    else:
        print('Nesta simulação, há várias pessoas que fazem anos a', repetido)

    input('Carrega em Enter para começar...')
    print('A gerar', n, 'aniversários', NUM_SIMULACOES, 'vezes...')
    sucessos = simular(n, NUM_SIMULACOES)
    p = probabilidade(sucessos, NUM_SIMULACOES)
    print('Em', NUM_SIMULACOES, 'grupos de', n, 'pessoas, houve aniversários repetidos', sucessos, 'vezes.')
    print('Isto quer dizer que a probabilidade é de', p, '%.')


if __name__ == '__main__':
    main()