import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

def conectar():
    conexao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")       
    )
    return conexao

def criar_banco():
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS petshop")
        cursor.execute("use petshop")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cadastros(
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome_cliente VARCHAR(100) NOT NULL,
                telefone VARCHAR(20),
                email VARCHAR(100),
                nome_pet VARCHAR(100) NOT NULL,
                especie VARCHAR(50),
                raca VARCHAR(50),
                idade INT
            )
        """)
        conexao.commit()
    except mysql.connector.Error as erro:
        print(f"Erro ao conectar ao banco de dados: {erro}")
    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()