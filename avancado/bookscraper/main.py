import scraper as srp
import tkinter as tk
from tkinter import messagebox
import os

# CRIANDO A JANELA DO PROJETO ##################################
main_path = os.path.dirname(os.path.abspath(__file__))  # caminho do arquivo main atual
photo_path = os.path.join(main_path, "background_img.png")  # "criando" o caminho da imagem background do app

root = tk.Tk()  # cria a janela do projeto
root.title("Client")  # cria o título do projeto
root.geometry("450x350")  # define o tamanho da janela
root.resizable(False, False)  # não permite redimensionar
################################################################


# CRINDO A FUNÇÃO A SER PASSADA PARA O COMMAND DO BOTÃO DO SCRAPER ######
def run_scraper():
    try:
        srp.main()
        messagebox.showinfo("Sucesso", "Raspagem concluída e dados salvos no arquivo CSV")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro durante a execução do scraper: {e}")

#########################################################################


# PERSONALIZANDO A JANELA ######################################
try:
    photo_image = tk.PhotoImage(file=photo_path, width=450, height=350)

    canvas = tk.Canvas(root, width=450, height=350)
    canvas.place(x=0, y=0, relwidth=1, relheight=1)
    canvas.create_image(0, 0, image=photo_image, anchor="nw")
except Exception as e:  # tratamento para caso a foto não seja carregada
    print(f"Erro ao carregar a imagem: {e}")
    canvas.configure(bg="#333333")

canvas.create_text(
    110, 100,
    text="Escolha a opção: ",
    font=("Arial", 15, "bold"),
    fill="white"
)  # cria o titulo das opções

monitor = tk.Button(  # criando botão
    root,  # janela a ser manipulada
    text="Raspagem de Dados",  # texto do botão
    command=run_scraper,  # função a ser executada ao clicar
    font=("Arial", 10, "bold")  # personalizando a fonte
)  # cria o botão do monitor de livros
monitor.place(x=40, y=117)  # posiciona o botão

outros = tk.Button(  # criando botão
    root,  # janela a ser manipulada
    text="Outros...",  # texto do botão
    font=("Arial", 10, "bold")  # personalizando a fonte
)  # cria o botão do monitor de livros
outros.place(x=40, y=146, width=142)  # posiciona o botão
################################################################


if __name__ == "__main__":
    root.mainloop()  # abrindo a janela
