import tkinter as tk
from tkinter import messagebox, simpledialog
import jogo as j
import databaseHandler as dH

class JogoForcaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Forca")
        self.root.geometry("600x400")

        self.frame_menu = tk.Frame(self.root)
        self.frame_jogo = tk.Frame(self.root)
        self.frame_scores = tk.Frame(self.root)

        self.criar_menu()
        self.mostrar_menu()

    def criar_menu(self):
        tk.Label(self.frame_menu, text="Jogo da Forca", font=("Arial", 24)).pack(pady=20)
        tk.Button(self.frame_menu, text="Jogar", command=self.iniciar_jogo, font=("Arial", 16)).pack(pady=10)
        tk.Button(self.frame_menu, text="Scores", command=self.mostrar_scores, font=("Arial", 16)).pack(pady=10)
        tk.Button(self.frame_menu, text="Sair", command=self.root.quit, font=("Arial", 16)).pack(pady=10)

    def mostrar_menu(self):
        self.frame_scores.pack_forget()
        self.frame_jogo.pack_forget()
        self.frame_menu.pack()

    def iniciar_jogo(self):
        self.frame_menu.pack_forget()
        self.frame_scores.pack_forget()
        self.frame_jogo.pack()
        j.jogar_gui(self)

    def mostrar_scores(self):
        self.frame_menu.pack_forget()
        self.frame_jogo.pack_forget()
        self.frame_scores.pack()

        # Limpar frame anterior
        for widget in self.frame_scores.winfo_children():
            widget.destroy()

        tk.Label(self.frame_scores, text="Scores", font=("Arial", 24)).pack(pady=20)

        dados = dH.listar_scores()
        if not dados:
            tk.Label(self.frame_scores, text="Nenhum score registrado.", font=("Arial", 14)).pack()
        else:
            for i, (nome, score) in enumerate(dados, 1):
                tk.Label(self.frame_scores, text=f"{i} -> {nome}, Score: {score}", font=("Arial", 12)).pack()

        tk.Button(self.frame_scores, text="Voltar ao Menu", command=self.mostrar_menu, font=("Arial", 16)).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = JogoForcaApp(root)
    root.mainloop() 