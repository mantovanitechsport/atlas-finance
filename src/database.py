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
            categoria TEXT NOT NULL,
            data TEXT NOT NULL,
            valor REAL NOT NULL
        )
    """)

    # Tabela de despesas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS despesas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            categoria TEXT NOT NULL,
            data TEXT NOT NULL,
            valor REAL NOT NULL
        )
    """)

    # Mantém compatibilidade com bancos criados antes de categoria e data.
    for tabela in ("receitas", "despesas"):
        colunas = [coluna[1] for coluna in cursor.execute(f"PRAGMA table_info({tabela})")]

        if "categoria" not in colunas:
            cursor.execute(
                f"ALTER TABLE {tabela} ADD COLUMN categoria TEXT NOT NULL DEFAULT ''"
            )

        if "data" not in colunas:
            cursor.execute(
                f"ALTER TABLE {tabela} ADD COLUMN data TEXT NOT NULL DEFAULT ''"
            )

    conexao.commit()
    conexao.close()

    print("Banco criado com sucesso!")


# ============================
# RECEITAS
# ============================

def cadastrar_receita(descricao, categoria, data, valor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO receitas (descricao, categoria, data, valor) VALUES (?, ?, ?, ?)",
        (descricao, categoria, data, valor)
    )

    conexao.commit()
    conexao.close()

    print("Receita cadastrada com sucesso!")


def listar_receitas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT id, descricao, categoria, data, valor FROM receitas ORDER BY id"
    )

    receitas = cursor.fetchall()

    conexao.close()

    return receitas


def editar_receita(id, descricao, categoria, data, valor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE receitas SET descricao = ?, categoria = ?, data = ?, valor = ? WHERE id = ?",
        (descricao, categoria, data, valor, id)
    )

    receita_atualizada = cursor.rowcount > 0

    conexao.commit()
    conexao.close()

    if receita_atualizada:
        print("Receita atualizada com sucesso!")
    else:
        print("Receita não encontrada.")

    return receita_atualizada


def excluir_receita(id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM receitas WHERE id = ?", (id,))

    receita_excluida = cursor.rowcount > 0

    conexao.commit()
    conexao.close()

    if receita_excluida:
        print("Receita excluída com sucesso!")
    else:
        print("Receita não encontrada.")

    return receita_excluida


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

def cadastrar_despesa(descricao, categoria, data, valor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO despesas (descricao, categoria, data, valor) VALUES (?, ?, ?, ?)",
        (descricao, categoria, data, valor)
    )

    conexao.commit()
    conexao.close()

    print("Despesa cadastrada com sucesso!")


def listar_despesas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT id, descricao, categoria, data, valor FROM despesas ORDER BY id"
    )

    despesas = cursor.fetchall()

    conexao.close()

    return despesas


def editar_despesa(id, descricao, categoria, data, valor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE despesas SET descricao = ?, categoria = ?, data = ?, valor = ? WHERE id = ?",
        (descricao, categoria, data, valor, id)
    )

    despesa_atualizada = cursor.rowcount > 0

    conexao.commit()
    conexao.close()

    if despesa_atualizada:
        print("Despesa atualizada com sucesso!")
    else:
        print("Despesa não encontrada.")

    return despesa_atualizada


def excluir_despesa(id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM despesas WHERE id = ?", (id,))

    despesa_excluida = cursor.rowcount > 0

    conexao.commit()
    conexao.close()

    if despesa_excluida:
        print("Despesa excluída com sucesso!")
    else:
        print("Despesa não encontrada.")

    return despesa_excluida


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
        "SELECT id, descricao, categoria, data, valor FROM receitas WHERE descricao LIKE ?",
        ("%" + texto + "%",)
    )

    receitas = cursor.fetchall()

    conexao.close()

    return receitas
