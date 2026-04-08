def imprimir_palavra_secreta(palavra, acertos):
    adivinha = ""
    for letra in palavra:
        if letra in acertos:
            adivinha += letra
        else:
            adivinha += '\u2588'
    print(f'ADIVINHE ({len(palavra)} letras): ')
    for letra in adivinha:
        print(f'{letra} ', end='')
    print()
    
    return adivinha

def desenhar_forca(erros):     
    score = 1000
    
    print("X==:==")
    print("X  :  ")
    if erros >= 1:
        print('X  O  ')
        score = 800
    else:
        print('X')
        
    linha2 = ""
    if erros == 2:
        linha2 = "  | "
        score = 600
    elif erros == 3:
        linha2 = " /| "
        score = 400
    elif erros >= 4:
        linha2 = " /|\\ "
        score = 200
    print(f"X{linha2}")
    
    linha3 = ""
    if erros == 5:
        linha3 += " / "
        score = 100
    elif erros >= 6:
        linha3 += " / \\ "
        score = 0
    print(f"X{linha3}")
    
    print(f"X\n=======")
    
    return score

# Funções para GUI
def calcular_score(erros):
    """Calcula o score baseado no número de erros."""
    if erros == 0:
        return 1000
    elif erros == 1:
        return 800
    elif erros == 2:
        return 600
    elif erros == 3:
        return 400
    elif erros == 4:
        return 200
    elif erros == 5:
        return 100
    else:
        return 0

def obter_palavra_adivinhada(palavra, acertos):
    """Retorna apenas a palavra adivinhada sem formatação."""
    adivinha = ""
    for letra in palavra:
        if letra in acertos:
            adivinha += letra
        else:
            adivinha += '\u2588'
    return adivinha

def imprimir_palavra_secreta_gui(palavra, acertos):
    adivinha_pura = obter_palavra_adivinhada(palavra, acertos)
    return f'ADIVINHE ({len(palavra)} letras): {" ".join(adivinha_pura)}'

def desenhar_forca_gui(canvas, erros):
    canvas.delete("all")  # Limpar canvas

    # Base
    canvas.create_line(50, 180, 150, 180, width=3)
    canvas.create_line(100, 180, 100, 50, width=3)
    canvas.create_line(100, 50, 140, 50, width=3)
    canvas.create_line(140, 50, 140, 70, width=3)

    if erros >= 1:
        # Cabeça
        canvas.create_oval(130, 70, 150, 90, width=2)

    if erros >= 2:
        # Corpo
        canvas.create_line(140, 90, 140, 130, width=2)

    if erros >= 3:
        # Braço esquerdo
        canvas.create_line(140, 100, 125, 115, width=2)

    if erros >= 4:
        # Braço direito
        canvas.create_line(140, 100, 155, 115, width=2)

    if erros >= 5:
        # Perna esquerda
        canvas.create_line(140, 130, 125, 145, width=2)

    if erros >= 6:
        # Perna direita
        canvas.create_line(140, 130, 155, 145, width=2)