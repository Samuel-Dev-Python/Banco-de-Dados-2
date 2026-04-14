from sqlalchemy import create_engine, Column, String, Integer, Enum, ForeignKey, distinct, CheckConstraint
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from random import randint, choice
DB_USER = "root"
DB_PASS = "root123"
DB_HOST = "localhost"
DB_PORT = "3366"
DB_NAME = "prova_Natan"

engine  = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")
_Sessao = sessionmaker(engine)
Base = declarative_base()

class Aluno(Base):
  __tablename__ = 'Alunos'
  
  id = Column(Integer, primary_key=True, autoincrement=True)
  nome = Column(String(50), nullable=False)
  sexo = Column(Enum('M', 'F'), nullable=False)
  campus = Column(String(30), nullable=False)


#Configura a tabela de Matricula
class Matricula(Base):
  __tablename__ = 'Matriculas'

  id = Column(Integer, primary_key=True, autoincrement=True)
  aluno_id = Column(Integer, ForeignKey('Alunos.id'), nullable=False)
  disciplina_id = Column(Integer, ForeignKey('Disciplinas.id'), nullable=False)
  semestre = Column(String(6), nullable=False)

  aluno = relationship('Aluno')
  disciplina = relationship('Disciplina')

class Disciplina(Base):
  __tablename__ = 'Disciplinas'

  id = Column(Integer, primary_key=True, autoincrement=True)
  nome = Column(String(30), nullable=False)
  vagas = Column(Integer, default=10, nullable= False )
  curso_id = Column(Integer, ForeignKey('Cursos.id'), nullable=False)

  curso = relationship('Curso')

  __table_args__ = (CheckConstraint('vagas >= 0', name='check_vagas_positivas'),)

#Configura a tabela de Cursos
class Curso(Base):
  __tablename__ = 'Cursos'

  id = Column(Integer, primary_key=True, autoincrement=True)
  nome = Column(String(30), nullable=False)



if __name__ == '__main__':
  Base.metadata.create_all(engine)
  with _Sessao() as sessao:


    add_alunos = [
        Aluno(nome="Ana", sexo="F", campus='goianesia'),
        Aluno(nome="Bruno", sexo="M", campus='goianesia'),
        Aluno(nome="Carlos", sexo="M", campus='goianesia'),
        Aluno(nome="Daniela", sexo="F", campus='goianesia'),
        Aluno(nome="Eduardo", sexo="M", campus='goianesia'),
        Aluno(nome="Fernanda", sexo="F", campus='anapolis'),
        Aluno(nome="Gabriel", sexo="M", campus='anapolis'),
        Aluno(nome="Helena", sexo="F", campus='anapolis'),
        Aluno(nome="Igor", sexo="M", campus='anapolis'),
        Aluno(nome="Julia", sexo="F", campus='anapolis'),
    ]

    sessao.add_all(add_alunos)
    sessao.commit()

    add_cursos = [
        Curso(nome="ADS"),
        Curso(nome="SI"),
        Curso(nome="CC"),
    ]

    sessao.add_all(add_cursos)
    sessao.commit()

    cursos_db = sessao.query(Curso).all()

    add_disciplinas = [
      Disciplina(nome='POO', curso_id=choice(cursos_db).id),
      Disciplina(nome='BD', curso_id=choice(cursos_db).id),
      Disciplina(nome='SO', curso_id=choice(cursos_db).id),
      Disciplina(nome='REDES', curso_id=choice(cursos_db).id)
    ]
    sessao.add_all(add_disciplinas)
    sessao.commit()

    alunos_db = sessao.query(Aluno).all()
    disciplinas_db = sessao.query(Disciplina).all()

    add_matriculas = []

    for _ in range(20):

      aluno = choice(alunos_db)
      ano = randint(2016, 2026)
      periodo = choice(['1', '2'])
      data = f'{ano}{periodo}'
      disciplina = choice(disciplinas_db)

      if disciplina.vagas > 0:
        
        add_matriculas = Matricula(
            aluno_id=aluno.id,
            disciplina_id=disciplina.id,
            semestre=data,
            )
        sessao.add(add_matriculas)
        disciplina.vagas -= 1
        print(f'Matrícula de {aluno.nome} em {disciplina.nome} realizada com sucesso. Vagas restantes: {disciplina.vagas}')
      else:
        print(f"Matrícula falhou: A disciplina {disciplina.nome} está sem vagas!")
    sessao.commit()