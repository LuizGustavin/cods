import tkinter as tk
import random

def verificar_clique(cor_clicada):
    global cor_texto, cores_disponiveis, pontuacao
    if cor_clicada == cor_texto:
        pontuacao += 1
        mensagem_label.config(text=f"Correto! Pontuação: {pontuacao}")
    else:
        mensagem_label.config(text=f"Incorreto! Pontuação: {pontuacao}")
    atualizar_jogo()

def atualizar_jogo():
    global cor_texto, cores_disponiveis
    cor_texto = random.choice(cores_disponiveis)
    cor_botao = random.choice(cores_disponiveis)
    label_cor_texto.config(text=cor_texto, fg=cor_botao, font=("Arial", 24, "bold"))

def iniciar_jogo():
    global pontuacao
    pontuacao = 0
    mensagem_label.config(text="Siga a cor!")
    atualizar_jogo()

janela = tk.Tk()
janela.title("Siga a Cor")

cores_disponiveis = ["red", "green", "blue", "yellow"]
cor_texto = ""
pontuacao = 0

label_instrucao = tk.Label(janela, text="Clique no botão com a COR do TEXTO!", font=("Arial", 14))
label_instrucao.pack(pady=10)

label_cor_texto = tk.Label(janela, text="", font=("Arial", 24, "bold"))
label_cor_texto.pack(pady=20)

frame_botoes = tk.Frame(janela)
frame_botoes.pack()

botoes_cores = {}
for cor in cores_disponiveis:
    botao = tk.Button(frame_botoes, text=cor.capitalize(), bg=cor,
                      command=lambda c=cor: verificar_clique(c))
    botao.pack(side=tk.LEFT, padx=5)
    botoes_cores[cor] = botao

mensagem_label = tk.Label(janela, text="", font=("Arial", 12, "italic"))
mensagem_label.pack(pady=10)

botao_iniciar = tk.Button(janela, text="Iniciar Jogo", command=iniciar_jogo)
botao_iniciar.pack(pady=10)

iniciar_jogo()
janela.mainloop()
