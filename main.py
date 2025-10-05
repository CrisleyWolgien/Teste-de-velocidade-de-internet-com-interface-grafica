from tkinter import *

from PIL import Image, ImageTk

import speedtest
import threading


co0 = "#f0f3f5"  # Preta
co1 = "#feffff"  # branca
co2 = "#3fb5a3"  # verde
co3 = "#fc766d"  # vermelha / red
co4 = "#403d3d"   # preta / black
co5 = "#4a88e8"  # Azul / Bblue


janela = Tk()
janela.title("SpeedTest")
janela.geometry("550x300")
janela.configure(background=co5)
janela.resizable(width=False, height=False)


#dividindo a janela em 2 frames

frame_logo = Frame(janela, width=550, height=80, bg=co1)
frame_logo.grid(row=0, column=0, pady=1, padx=0, sticky=NSEW)

frame_corpo = Frame(janela, width=550, height=320, bg=co1)
frame_corpo.grid(row=1, column=0, pady=5, padx=0, sticky=NSEW)

#configurando o frame logo

imagem = Image.open("speed.png")
imagem = imagem.resize((70,70))
imagem = ImageTk.PhotoImage(imagem)

l_logo_imagem = Label(frame_logo, height=60, image=imagem, compound=LEFT, padx=10, anchor="nw", font=("Ivy 16 bold"), bg=co1, fg=co3)
l_logo_imagem.place(x=20, y=10)

l_logo_nome = Label(frame_logo, text="Internet Speed Test",  compound=LEFT, padx=10, anchor=NE, font=("Ivy 30 bold"), bg=co1, fg=co4)
l_logo_nome.place(x=100, y=15)

#configurando o frame do corpo 


#função para coletar os dados 
def testar_velocidade():
    st = speedtest.Speedtest()
    l_carregando["text"] = ("carregando")

    velocidade_download = (f"{'{:.2f}'.format(st.download() / 1_000_000)}")
    l_download["text"] = velocidade_download
    
    velocidade_upload = (f"{'{:.2f}'.format(st.upload() / 1_000_000)}")
    l_upload["text"] = velocidade_upload

def main():
    threading.Thread(target=testar_velocidade).start()
     


l_download = Label(frame_corpo, text="", anchor=NW, font=("Arial 30 bold"), bg=co1, fg=co4)
l_download.place(x=70, y=55)
l_mbps_download = Label(frame_corpo, text="Mbps dowload", anchor=NW, font=("Ivy 13"), bg=co1, fg=co4)
l_mbps_download.place(x=55, y=100)

imagem_down = Image.open("down.png")
imagem_down = imagem_down.resize((60,60))
imagem_down = ImageTk.PhotoImage(imagem_down)

l_logo_imagem_down = Label(frame_corpo, height=60, image=imagem_down, compound=LEFT, padx=10, anchor="nw", font=("Ivy 16 bold"), bg=co1, fg=co3)
l_logo_imagem_down.place(x=200, y=60)

imagem_up = Image.open("up.png")
imagem_up = imagem_up.resize((60,60))
imagem_up = ImageTk.PhotoImage(imagem_up)

l_logo_imagem_up = Label(frame_corpo, height=60, image=imagem_up, compound=LEFT, padx=10, anchor="nw", font=("Ivy 16 bold"), bg=co1, fg=co3)
l_logo_imagem_up.place(x=280, y=60)

l_upload = Label(frame_corpo, text="", anchor=NW, font=("Arial 30 bold"), bg=co1, fg=co4)
l_upload.place(x=380, y=55)
l_mbps_upload = Label(frame_corpo, text="Mbps upload", anchor=NW, font=("Ivy 13"), bg=co1, fg=co4)
l_mbps_upload.place(x=365, y=100)

l_carregando = Label (frame_corpo, text="" ,anchor=NW, font=("Arial 15 "), bg=co1, fg=co4)
l_carregando.place(relx=0.5, rely=0.1, anchor="center")


button_testar = Button(frame_corpo, command=main, text="Inicar Teste", font=("Ivy 16 bold"),relief=RAISED, bg=co5, overrelief=RIDGE, fg=co1)
button_testar.place(x=190, y=150)





janela.mainloop()