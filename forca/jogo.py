import desenhos as d
import databaseHandler as dH
from random import choice
import tkinter as tk
from tkinter import messagebox, simpledialog
import os

def jogar_gui(app):
    # Limpar frame
    for widget in app.frame_jogo.winfo_children():
        widget.destroy()

    # Carregar palavras
    lista_palavras = []
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        palavras_path = os.path.join(script_dir, '..', 'palavras.txt')
        with open(palavras_path, 'r') as arquivo:
            for linha in arquivo:
                palavra = linha.strip()
                lista_palavras.append(palavra)
    except:
        messagebox.showerror("Erro", "Não foi possível carregar a lista de palavras.")
        app.mostrar_menu()
        return

    palavra_sorteada = choice(lista_palavras)

    # Variáveis do jogo
    digitadas = []
    acertos = []
    erros = 0
    score = 0

    # Pedir nome
    nome = simpledialog.askstring("Nome", "Qual é o seu nome?")
    if not nome:
        app.mostrar_menu()
        return

    # Elementos da interface
    tk.Label(app.frame_jogo, text=f"Bem-vindo, {nome}!", font=("Arial", 16)).pack(pady=10)

    label_palavra = tk.Label(app.frame_jogo, text="", font=("Arial", 20))
    label_palavra.pack(pady=10)

    canvas_forca = tk.Canvas(app.frame_jogo, width=200, height=200)
    canvas_forca.pack()

    label_letras = tk.Label(app.frame_jogo, text="Letras digitadas: ", font=("Arial", 12))
    label_letras.pack()

    entry_letra = tk.Entry(app.frame_jogo, font=("Arial", 14))
    entry_letra.pack(pady=5)

    def tentar_letra(event=None):
        nonlocal erros, score, digitadas, acertos
        tentativa = entry_letra.get().lower().strip()
        entry_letra.delete(0, tk.END)

        if not tentativa or len(tentativa) != 1 or not tentativa.isalpha():
            messagebox.showwarning("Aviso", "Digite uma letra válida.")
            return

        if tentativa in digitadas:
            messagebox.showinfo("Info", "Você já usou essa letra!")
            return

        digitadas.append(tentativa)
        label_letras.config(text=f"Letras digitadas: {' '.join(digitadas)}")

        if tentativa in palavra_sorteada:
            acertos.append(tentativa)
        else:
            erros += 1
        
        # Atualizar score sempre
        score = d.calcular_score(erros)
        d.desenhar_forca_gui(canvas_forca, erros)

        adivinha_exibicao = d.imprimir_palavra_secreta_gui(palavra_sorteada, acertos)
        label_palavra.config(text=adivinha_exibicao)

        # Verificar vitória
        adivinha_pura = d.obter_palavra_adivinhada(palavra_sorteada, acertos)
        if adivinha_pura == palavra_sorteada:
            messagebox.showinfo("Vitória", f'PARABÉNS {nome}! VOCÊ VENCEU!')
            dH.inserir_score(nome, score)
            app.mostrar_menu()
            return

        # Verificar derrota
        if erros == 6:
            messagebox.showinfo("Derrota", f'QUE PENA {nome}! VOCÊ PERDEU! A palavra era "{palavra_sorteada}".')
            dH.inserir_score(nome, score)
            app.mostrar_menu()
            return

    entry_letra.bind("<Return>", tentar_letra)
    tk.Button(app.frame_jogo, text="Tentar Letra", command=tentar_letra, font=("Arial", 14)).pack(pady=10)
    tk.Button(app.frame_jogo, text="Voltar ao Menu", command=app.mostrar_menu, font=("Arial", 14)).pack(pady=10)

    # Inicializar
    adivinha_exibicao = d.imprimir_palavra_secreta_gui(palavra_sorteada, acertos)
    label_palavra.config(text=adivinha_exibicao)
    d.desenhar_forca_gui(canvas_forca, erros)

def jogar():
    # Função original mantida para compatibilidade, mas não usada na GUI
    pass