from sqlalchemy import create_engine, Column, String, Integer, Enum, ForeignKey, exists
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from database import engine, Aluno, Matricula, Disciplina, Curso, _Sessao



    #1	verifique se um aluno existe
def List3_questao1():
    with _Sessao() as sessao:
        print('Pergunta 1')
        aluno_existe = sessao.query(Aluno).filter(Aluno.id == 1).first()
        if aluno_existe is None:
            print('Aluno não existe')
        else:
            print('Aluno existe')

        print()
        print()

    #verifique se uma disciplina existe
def List3_questao2():
    with _Sessao() as sessao:
        print('Pergunta 2')
        disciplina_existe = sessao.query(Disciplina).filter(Disciplina.nome == 'POO').first()
        if disciplina_existe is None:
            print('Disciplina não existe')
        else:
            print('Disciplina existe')

        print()
        print()

    #3	insira uma matricula em matriculas; 4	confirme com commit.
def List3_questao3_4():
    with _Sessao() as sessao:
        print('Pergunta 3 e 4')

        try:
            nova_matricula = Matricula(
                aluno_id = 1,
                semestre='20252',
                disciplina_id=1
            )
            sessao.add(nova_matricula)
            sessao.commit()

            print('Matricula adicionada com sucesso')

        except Exception as e:
            sessao.rollback()
            print(f'Erro na Matricula {e}')

