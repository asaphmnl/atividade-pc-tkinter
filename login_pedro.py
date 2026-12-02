import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Login")
janela.geometry("360x200")

certoUser = "Aluno"
certoSenha ="12345"


def check():
    entrar = (user.get())
    entrar1 = (senha.get())
    if entrar == "Aluno" and entrar1 == "12345":
        messagebox.showinfo(title = "Bem-Vindo",message = "Bem-vindo(a), aluno!")
    elif entrar == "" or entrar1 == "":
        messagebox.showwarning(title = "Erro",message = "Preencha todos os campos")
    else:
        messagebox.showwarning(title = "Erro",message = "Usuário ou senha incorretos")
    




user= tk.Entry(janela)
texto1 = tk.Label(text = "Usuário")
senha=tk.Entry(janela,show="*")
texto = tk.Label(text = "Senha")
entrar = tk.Button(text = "Entrar",command = check)
limpar = tk.Button(text = "Limpar")





user.pack(), texto1.pack()
senha.pack()
texto.pack()
entrar.pack(),limpar.pack()

janela.mainloop()