import tkinter as tk
from tkinter import messagebox
janela = tk.Tk()
janela.title("Contador de cliques")
janela.geometry("360x200")

contador = 0

     


def numero_muda():
    global contador
    contador += 1
    numero.config(text = f"{contador}")
    if contador >= 10:
             numero.config(text =f"{contador}", fg = "Red")
    if contador <10:
            numero.config(text =f"{contador}", fg = "Black")
    if contador == 10:
        messagebox.showinfo(title="parabens", message = "Você chegou a 10!")
    


    

def zero():
    global contador 
    contador = 0
    numero.config(text =f"{contador}")


numero = tk.Label(janela, text = f"{contador}", font = ("Arial", 40), fg = "black")
button = tk.Button(janela, text = "+1", font = ("Arial", 18),command = numero_muda)
zerar = tk.Button(janela, text = "zerar", font = ("Arial", 18),command = zero)









numero.pack()
button.pack()
zerar.pack()

janela.mainloop()