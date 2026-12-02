import os
import sqlite3
from datetime import datetime

# O arquivo do banco fica na mesma pasta do projeto,
# não importa de onde o programa seja executado.
PASTA = os.path.dirname(os.path.abspath(__file__))
DB_NOME = os.path.join(PASTA, "imc.db")


def conectar():
    # Se o arquivo imc.db não existir, o SQLite cria na hora.
    return sqlite3.connect(DB_NOME)


def criar_tabela():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                peso REAL NOT NULL,
                altura REAL NOT NULL,
                imc REAL NOT NULL,
                classificacao TEXT NOT NULL,
                data_hora TEXT NOT NULL
            )
        """)


def salvar_calculo(nome, peso, altura, imc, classificacao):
    with conectar() as conn:
        conn.execute(
            "INSERT INTO calculos (nome, peso, altura, imc, classificacao, data_hora) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (nome, peso, altura, imc, classificacao,
             datetime.now().strftime("%d/%m/%Y %H:%M"))
        )


def listar_calculos():
    with conectar() as conn:
        return conn.execute(
            "SELECT nome, peso, altura, imc, classificacao, data_hora "
            "FROM calculos ORDER BY id DESC"
        ).fetchall()


def buscar_por_nome(nome):
    with conectar() as conn:
        return conn.execute(
            "SELECT nome, peso, altura, imc, classificacao, data_hora "
            "FROM calculos WHERE nome LIKE ? ORDER BY id DESC",
            (f"%{nome}%",)
        ).fetchall()
