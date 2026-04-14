from sqlalchemy import create_engine, Column, String, Integer, Enum, ForeignKey, exists, text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from database import engine, Aluno, Matricula, Disciplina, Curso, _Sessao


def fragmentacao():
    with _Sessao() as sessao:
        sessao.execute(text('DROP TABLE IF EXISTS alunos_goianesia;'))
        sessao.execute(text('DROP TABLE IF EXISTS alunos_anapolis;'))

        sessao.execute(text('CREATE TABLE alunos_goianesia AS SELECT * FROM Alunos WHERE campus = "goianesia";'))

        sessao.execute(text('CREATE TABLE alunos_anapolis AS SELECT * FROM Alunos WHERE campus = "anapolis";'))

        print('tabela aluno_goianesia e aluno_anapolis')        


def view():
    with _Sessao() as sessao:
        sessao.execute(text('DROP VIEW IF EXISTS alunos_global;'))

        sessao.execute(text('CREATE VIEW alunos_global AS SELECT * FROM alunos_goianesia UNION ALL SELECT * FROM alunos_anapolis;'))

        print('View criada com sucesso')


def main():
    fragmentacao()
    view()


if __name__ == '__main__':
    main()



