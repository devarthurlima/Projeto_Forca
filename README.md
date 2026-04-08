# 🪓 Jogo da Forca com Interface Gráfica

Este é um projeto clássico de **Jogo da Forca** desenvolvido em Python. O diferencial deste projeto é a utilização de uma interface gráfica amigável e um sistema de persistência de dados para salvar os recordes dos jogadores.

---

## 🚀 Funcionalidades

* **Interface Gráfica:** Construída com a biblioteca `Tkinter`.
* **Banco de Dados:** Armazenamento de scores (pontuações) utilizando `SQLite3`.
* **Palavras Aleatórias:** O jogo seleciona palavras de forma randômica a partir de um arquivo de texto.
* **Ranking:** Sistema de histórico de pontuações integrado.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3** (Linguagem principal)
* **Tkinter:** Para a interface visual, janelas de diálogo (`messagebox`) e entrada de dados (`simpledialog`).
* **SQLite3:** Para gerenciar o banco de dados local `scores.db`.
* **Random (Choice):** Para o sorteio das palavras.

---

## 📁 Estrutura do Projeto

* `main.py`: Ponto de entrada do aplicativo.
* `jogo.py`: Lógica principal da partida.
* `desenhos.py`: Contém a lógica visual da forca e dos estados do personagem.
* `databaseHandler.py`: Gerencia a conexão, criação de tabelas e salvamento de scores.
* `fileHandler.py`: Responsável por ler o arquivo de palavras.
* `palavras.txt`: Lista de palavras disponíveis para o jogo.

---

## 🔧 Como Rodar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/devarthurlima/Projeto_Forca.git

2. **Execute o jogo:**
   > **Atenção:** Execute o comando `cd Projeto_Forca` e , em seguida , rode `python forca/main.py` a partir da raiz do projeto clonado.
