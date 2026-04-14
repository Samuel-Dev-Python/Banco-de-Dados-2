from sqlalchemy import create_engine, Column, String, Integer, Enum, ForeignKey, distinct
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from random import choice, randint
from database import engine, Aluno, Matricula, Disciplina, Curso


_Sessao = sessionmaker(engine)

  #1	Nomes dos alunos do curso CC
def List2_questao1():
  with _Sessao() as sessao:
    print('Pergunta 1')
    alunos_cc = sessao.query(Aluno.nome).join(Matricula, Matricula.aluno_id == Aluno.id).join(Disciplina, Matricula.disciplina_id == Disciplina.id).join(Curso, Disciplina.curso_id == Curso.id).filter(Curso.nome == 'CC').distinct().all()
    for aluno in alunos_cc:
      print(aluno[0])

    print()
    print()


  #2	Nomes das alunas do curso CC.
  
def List2_questao2():
  with _Sessao() as sessao:
    print('Pergunta 2')
    alunas_cc = sessao.query(Aluno.nome).join(Matricula, Matricula.aluno_id == Aluno.id).join(Disciplina, Matricula.disciplina_id == Disciplina.id).join(Curso, Disciplina.curso_id == Curso.id).filter(Curso.nome == 'CC', Aluno.sexo == 'F').distinct().all()
    for aluna in alunas_cc:
      print(aluna[0])

    print()
    print()

  #3	(Nome do aluno, Nome do curso).
def List2_questao3():
  with _Sessao() as sessao:
    print('Pergunta 3')
    resultado = sessao.query(Aluno.nome, Curso.nome).join(Matricula, Matricula.aluno_id == Aluno.id).join(Disciplina, Matricula.disciplina_id == Disciplina.id).join(Curso, Disciplina.curso_id == Curso.id).distinct().all()
    for nome_aluno, nome_curso in resultado:
      print(f'{nome_aluno} -- {nome_curso}')

    print()
    print()

  #4	Alunos matriculados no semestre 2026.1.
def List2_questao4():
  with _Sessao() as sessao:
    print('Pergunta 4')
    resultado_semestre = sessao.query(Aluno.nome).join(Matricula).filter(Matricula.semestre == '20251').distinct().all()
    for aluno in resultado_semestre:
      print(aluno[0])

    print() 
    print() 

  #4 (Nome do aluno, Disc) das matrículas em 2026.1.
def List2_questao5():
  with _Sessao() as sessao:
    print('Pergunta 5')
    resultado_aluno = sessao.query(Aluno.nome, Disciplina.nome).join(Matricula, Matricula.aluno_id == Aluno.id).join(Disciplina, Matricula.disciplina_id ==Disciplina.id).filter(Matricula.semestre == '20251').all()
    for nome, disciplina in resultado_aluno:
      print(f'{nome} -- {disciplina}')
