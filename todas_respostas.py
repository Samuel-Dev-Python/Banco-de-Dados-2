from lista2 import List2_questao1, List2_questao2, List2_questao3, List2_questao4, List2_questao5
from lista3 import List3_questao1, List3_questao2, List3_questao3_4
from crud_lista3 import list_aluno, list_disciplinas, list_matriculas, deletar_matricula
from lista4 import controle_acesso, backaup_mysql
from lista5 import fragmentacao, view


def main():

    print('Lista 2:\n')
    List2_questao1()
    List2_questao2()
    List2_questao3()
    List2_questao4()
    List2_questao5()

    print('\nLista 3:')
    List3_questao1()
    List3_questao2()
    List3_questao3_4()
    list_aluno()
    list_disciplinas()
    list_matriculas()
    deletar_matricula(1)

    print('\nLista 4:')
    controle_acesso()
    backaup_mysql()

    print('\nLista 5:')
    fragmentacao()
    view()


if __name__ == '__main__':
    main()
