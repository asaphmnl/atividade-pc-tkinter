import tkinter as tk
janela = tk.Tk()
janela.title("Cartão de visita")
janela.geometry("360x200")  
janela.configure(bg="blue")
janela.resizable=(False, False)

nome = tk.Label(janela, text= "Pedro", font =("Arial", 20,"bold"), fg = "Black", bg = "teal")
curso = tk.Label(janela, text="Informática", font = ("Arial", 18),bg = "teal",fg = "navy")
escola = tk.Label(janela, text = "Etec Alberto Santos Dummont", font = ("Arial",18, ),bg = "teal",fg = "darkslateblue")


fechar = tk.Button(janela, text = "Fechar",command=janela.destroy,)

nome.pack()
curso.pack()
escola.pack()
fechar.pack()

escola.place(x= 20, y = 125)

janela.mainloop()