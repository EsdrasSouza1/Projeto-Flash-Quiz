import tkinter as tk # Para usar o widget de abas (Notebook), precisamos importar o 'themed tkinter' (ttk)
from tkinter import ttk

#---- configuração da janela principal

janela = tk.Tk()
janela.title("Flash Quiz")
janela.geometry("800x600")
janela.configure(bg="#f0f0f0")


#------------------------------------------------------------------------------
# Cabeçalho Superior
frame_cabecalho = tk.Frame(janela, height = 60 ,bg = "#dcdcdc") #parte de cima (60 é quanto ocupa, bg background)
#------------------------------------------------------------------------------


#o "pack" é um dos jeitos de posicionar o elemento
#fill='x' faz o frame ocupar toda a largura da janela
frame_cabecalho.pack (fill = 'x')

# "last dentro do frame do cabeçalho"
label_nome = tk.Label(frame_cabecalho, text = "Flash Quiz" ,font = ("Arial", 24 , "bold"), bg = "#dcdcdc")
label_nome.pack (pady = 10) #pady dá um espaçamento vertical


# Abas centrais -----------------------------
#Controlador de abas (notebook)

abas_notebook = ttk.Notebook(janela)

#Frame pra cada aba

frame_estudar = tk.Frame(abas_notebook, bg = "#ffffff")
frame_revisar = tk.Frame(abas_notebook, bg = "#ffffff")
frame_aprender = tk.Frame(abas_notebook, bg= "#ffffff")


#Nome nos frames 
abas_notebook.add (frame_estudar, text = "Estudar")
abas_notebook.add (frame_revisar, text = "Revisar")
abas_notebook.add (frame_aprender, text = "Aprender")

abas_notebook.pack(expand = True, fill = 'both', padx = 10, pady = 10)


# Textos simples para ver funcionamento das abas
tk.Label(frame_estudar, text = "Conteúdo da Aba Estudar", font = ("Arial", 16)) .pack (pady = 50)
tk.Label(frame_revisar, text = "Conteúdo da Aba Revisar", font = ("Arial", 16)) .pack (pady = 50)
tk.Label(frame_aprender, text ="Conteúdo da Aba Aprender", font = ("Arial", 16)) .pack  (pady = 50)



janela.mainloop()
