from sqlalchemy import create_engine, Column, String, Integer, Enum, ForeignKey, exists, text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from database import engine, Aluno, Matricula, Disciplina, Curso, _Sessao
import subprocess
import datetime
import os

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
    

def backup_mysql():
    container= 'mysql-db'
    db_name= 'prova_Natan'
    user= 'root'
    password= 'root123'
    filename= f"backup_{db_name}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.sql"

    cmd = f'docker exec {container} mysqldump -u {user} -p{password} --set-gtid-purged=OFF "{db_name}"'

    try:
        with open(filename, 'w') as f:
            subprocess.run(cmd, shell=True, stdout=f,check=True)
        print(f'Backup realizado com sucesso {filename}')
        return filename
    except subprocess.CalledProcessError as err:
        print(f'Erro ao realizar o backup: {err}')
        return None


def remover_dados():
    with _Sessao() as sessao:
        try:
            print("Removendo dados do banco...")
            sessao.execute(text("DROP DATABASE IF EXISTS prova_Natan;"))
            sessao.execute(text("CREATE DATABASE prova_Natan;"))
            sessao.execute(text("USE prova_Natan;"))
            sessao.commit()
            print("Banco de dados limpo (removido e recriado).")
        except Exception as err:
            print(f"Erro ao remover dados: {err}")
            sessao.rollback()    
    

def restaurar_backup(filename):
    if not filename or not os.path.exists(filename):
        print("Arquivo de backup inválido ou não encontrado!")
        return

    container = 'mysql-db'
    db_name = 'prova_Natan'
    user = 'root'
    password = 'root123'    

    cmd = f'docker exec -i {container} mysql -u {user} -p{password} "{db_name}" < {filename}'

    try:
        print(f"Restaurando backup a partir do arquivo '{filename}'...")
        subprocess.run(cmd, shell=True, check=True)
        print("Restruturação/Restauração concluída com sucesso!")
    except subprocess.CalledProcessError as err:
        print(f"Erro ao restaurar o banco: {err}")



def main():
    controle_acesso()
    backup_mysql()
    print("\n--- INICIANDO ROTINA DE BACKUP E RESTAURAÇÃO ---\n")
    arquivo_backup = backup_mysql()
    if arquivo_backup:
        remover_dados()
        restaurar_backup(arquivo_backup)

if __name__ == '__main__':
    main()
