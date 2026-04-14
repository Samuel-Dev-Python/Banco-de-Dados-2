from sqlalchemy import create_engine, Column, String, Integer, Enum, ForeignKey, exists, text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from database import engine, Aluno, Matricula, Disciplina, Curso, _Sessao
import subprocess
import datetime

def controle_acesso():
    with _Sessao() as sessao:
        try:
            sessao.execute(text("CREATE USER IF NOT EXISTS 'aluno'@'localhost' IDENTIFIED BY 'aluno123';"))
            sessao.execute(text("CREATE USER IF NOT EXISTS 'professor'@'localhost' IDENTIFIED BY 'professor123';"))

            sessao.execute(text("GRANT SELECT ON prova_Natan.* TO 'aluno'@'localhost';"))
            sessao.execute(text("GRANT SELECT ON prova_Natan.* TO 'professor'@'localhost';"))

            sessao.execute(text("GRANT UPDATE ON prova_Natan.Cursos TO 'professor'@'localhost';"))
            sessao.execute(text("GRANT UPDATE ON prova_Natan.Disciplinas TO 'professor'@'localhost';"))
            sessao.execute(text("GRANT UPDATE ON prova_Natan.Matriculas TO 'professor'@'localhost';"))

            sessao.execute(text("GRANT UPDATE ON prova_Natan.Alunos TO 'professor'@'localhost';"))  

            sessao.execute(text("REVOKE UPDATE ON prova_Natan.Alunos FROM 'professor'@'localhost';"))

            sessao.execute(text("FLUSH PRIVILEGES;"))

            print('Controle de acesso configurado com sucesso')

        except Exception as err:
            print(f"Erro ao configurar o controlo de acesso: {err}")
    

def backaup_mysql():
    container= 'mysql-db'
    db_name= 'prova_Natan'
    user= 'root'
    password= 'root123'
    filename= f"backup_{db_name}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.sql"

    cmd = f'docker exec {container} mysqldump -u {user} -p{password} "{db_name}"'

    with open(filename, 'w') as f:
        subprocess.run(cmd, shell=True, stdout=f,check=True)

    
    print(f'backup realizado: {filename}')

def main():
    controle_acesso()
    backaup_mysql()

if __name__ == '__main__':
    main()
