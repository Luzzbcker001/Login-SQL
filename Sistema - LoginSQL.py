import tkinter as tk
import sqlite3

# ---------------------
# BANCO DE DADOS
# ---------------------
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS contas_system (
               id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               usuario TEXT NOT NULL UNIQUE,
               senha TEXT NOT NULL
               )""")

# cria admin só se não existir
cursor.execute("SELECT usuario FROM contas_system WHERE usuario = 'admin'")
if cursor.fetchone() is None:
    cursor.execute("INSERT INTO contas_system (usuario, senha) VALUES ('admin', 'admin')")
    conexao.commit()

# ---------------------
# INTERFACE
# ---------------------
janela = tk.Tk()
janela.title("Login")
janela.geometry("500x500")

login = tk.Frame(janela)
login.pack()

tk.Label(login, text="Usuário").pack()
usuario_entry = tk.Entry(login)
usuario_entry.pack()

tk.Label(login, text="Senha").pack()
senha_entry = tk.Entry(login)
senha_entry.pack()

result = tk.Label(login, text="")
result.pack()

def try_login():
    usuario = usuario_entry.get()
    senha = senha_entry.get()

    cursor.execute("SELECT * FROM contas_system WHERE usuario=? AND senha=?", (usuario, senha))
    dados = cursor.fetchone()

    if dados:
        login.pack_forget()
        system.pack()
    else:
        result['text'] = "Não foi possivel conectar"

def registrar():
    login.pack_forget()
    register.pack()

tk.Button(login, text="Entrar", command=try_login).pack()
tk.Button(login, text="Criar conta", command=registrar).pack()

system = tk.Frame()
tk.Label(system, text="Bem vindo ao nosso sistema!!").pack()

# ---------------------
# CADASTRO
# ---------------------
register = tk.Frame(janela)

tk.Label(register, text="Usuario").pack()
usuario_create = tk.Entry(register)
usuario_create.pack()

tk.Label(register, text="Senha").pack()
senha_create = tk.Entry(register)
senha_create.pack()

debug = tk.Label(register, text="")
debug.pack()

def criar():
    usuario = usuario_create.get()
    senha = senha_create.get()

    if usuario.strip() == "" or senha.strip() == "":
        debug['text'] = "Usuario invalido"
        return

    try:
        cursor.execute("INSERT INTO contas_system (usuario, senha) VALUES (?, ?)", (usuario, senha))
        conexao.commit()

        register.pack_forget()
        login.pack()
        debug['text'] = ""

    except sqlite3.IntegrityError:
        debug['text'] = "Usuario já utilizado"

tk.Button(register, text="Criar conta", command=criar).pack()

janela.mainloop()