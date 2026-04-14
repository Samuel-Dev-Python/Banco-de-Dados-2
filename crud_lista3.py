from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Enum
from database import engine, Aluno, Matricula, Curso, Disciplina

Base = declarative_base()
_Sessao = sessionmaker(engine)

def main():
    
    deletar_matricula(1)

def list_aluno():
    print('\nListagem de aluno:')
    with _Sessao() as sessao:
        all_aluno = sessao.query(Aluno.nome).all()
        for (nome, ) in all_aluno:
            print(nome)


def list_disciplinas():
    print('\nListagem de disciplinas:')
    with _Sessao() as sessao:
        all_disciplinas = sessao.query(Disciplina.nome).all()
        for (disciplana, ) in all_disciplinas:
            print(disciplana)


def list_matriculas(semestre='20251'):
    print('\nListagem de matriculas:')
    with _Sessao() as sessao:
        all_matriculas = sessao.query(Aluno.nome).join(Matricula, Matricula.aluno_id == Aluno.id).filter(Matricula.semestre == semestre).distinct().all()
        if not all_matriculas:
            print('Nenhuma matricula encontrada nesse semestre')
        else:
            for (matricula, ) in all_matriculas:
                print(matricula)


def deletar_matricula(matricula):
    print('\nDeletar matricula:')
    with _Sessao() as sessao:
        try:
            uma_matricula = sessao.query(Matricula).filter(Matricula.id == matricula).first()
            if uma_matricula:
                sessao.delete(uma_matricula)
                sessao.commit()
                print('Delete com sucesso')
            else:
                print('Matricula não encontrada')
        except Exception as err:
            sessao.rollback()
            print(err)

if __name__ == "__main__":
    main()