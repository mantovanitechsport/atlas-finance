import sqlite3


# ============================
# CONEXÃO COM O BANCO
# ============================

def conectar():
    return sqlite3.connect("database/atlas.db")


# ============================
# CRIAÇÃO DAS TABELAS
# ============================

def criar_banco():
    conexao = conectar()
    cursor = conexao.cursor()

    # Tabela de receitas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS receitas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL
        )
    """)

    # Tabela de despesas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS despesas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()

    print("Banco criado com sucesso!")


# ============================
# RECEITAS
# ============================

def cadastrar_receita(descricao, valor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO receitas (descricao, valor) VALUES (?, ?)",
        (descricao, valor)
    )

    conexao.commit()
    conexao.close()

    print("Receita cadastrada com sucesso!")


def listar_receitas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM receitas ORDER BY id")

    receitas = cursor.fetchall()

    conexao.close()

    return receitas


def total_receitas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT SUM(valor) FROM receitas")

    total = cursor.fetchone()[0]

    conexao.close()

    return total if total is not None else 0


# ============================
# DESPESAS
# ============================

def cadastrar_despesa(descricao, valor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO despesas (descricao, valor) VALUES (?, ?)",
        (descricao, valor)
    )

    conexao.commit()
    conexao.close()

    print("Despesa cadastrada com sucesso!")


def listar_despesas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM despesas ORDER BY id")

    despesas = cursor.fetchall()

    conexao.close()

    return despesas


def total_despesas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT SUM(valor) FROM despesas")

    total = cursor.fetchone()[0]

    conexao.close()

    return total if total is not None else 0
def pesquisar_receitas(texto):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM receitas WHERE descricao LIKE ?",
        ("%" + texto + "%",)
    )

    receitas = cursor.fetchall()

    conexao.close()

    return receitas
