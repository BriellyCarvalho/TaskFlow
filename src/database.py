import os
from pathlib import Path

import pymysql
from dotenv import load_dotenv

# Localiza e carrega as configurações do projeto
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def conectar():
    """Estabelece conexão com o banco de dados MySQL."""

    return pymysql.connect(
        host=os.getenv("MYSQL_HOST"),
        port=int(os.getenv("MYSQL_PORT", 3306)),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )


def criar_tabela():
    """Cria a tabela de tarefas caso ainda não exista."""

    conexao = conectar()

    try:
        with conexao.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tarefas (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    titulo VARCHAR(150) NOT NULL,
                    descricao TEXT,
                    status VARCHAR(30) NOT NULL DEFAULT 'A Fazer',
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

        conexao.commit()

    finally:
        conexao.close()
