import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Convertor Celsius Fahrenheit")
janela.geometry("360x200")





def convert():
    try:
        converter = float(celsius.get().replace(",", "."))
        f= converter *9/5+32
        resultado_text.config(text =f"Resultado(f) = {f}")
    except ValueError:
         messagebox.showinfo(title = "Erro",message = "Só pode colocar Letras")

far=0

def limpar():
    celsius.delete("0", tk.END)

celsius = tk.Entry(janela)
texto = tk.Label(text = "Celsius")
converter = tk.Button(text = "Converter",command = convert)
resultado_text = tk.Label(text = f"Resultado(F) : {far}")
botao_limpar = tk.Button(text = "Limpar",command = limpar)






celsius.pack()
texto.pack()
converter.pack()
botao_limpar.pack()
resultado_text.pack()

janela.mainloop()