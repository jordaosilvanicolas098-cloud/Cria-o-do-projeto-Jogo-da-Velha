
# Cores das peças
AZUL = "\033[94m"
VERMELHO = "\033[91m"
RESET = "\033[0m"


# Estado inicial do jogo
tabuleiro = [" "] * 9
jogador = "X"
jogo_ativo = True


# Colorir as peças
def colorir_peca(peca):

    if peca == "X":
        return AZUL + peca + RESET

    elif peca == "O":
        return VERMELHO + peca + RESET

    else:
        return peca


# Mostrar o tabuleiro (ATUALIZADO)
def mostrar_tabuleiro():

    pecas = []

    for i in range(9):

        if tabuleiro[i] == " ":
            pecas.append(str(i + 1))

        else:
            pecas.append(colorir_peca(tabuleiro[i]))

    print()
    print("+-----+-----+-----+")
    print(f"|  {pecas[0]}  |  {pecas[1]}  |  {pecas[2]}  |")
    print("+-----+-----+-----+")
    print(f"|  {pecas[3]}  |  {pecas[4]}  |  {pecas[5]}  |")
    print("+-----+-----+-----+")
    print(f"|  {pecas[6]}  |  {pecas[7]}  |  {pecas[8]}  |")
    print("+-----+-----+-----+")
    print()


# Validar a posição escolhida
def validar_jogada(posicao):

    if posicao < 0 or posicao > 8:
        return False

    if tabuleiro[posicao] != " ":
        return False

    return True


# Realizar a jogada
def realizar_jogada(posicao, jogador):

    if validar_jogada(posicao) == True:
        tabuleiro[posicao] = jogador
        return True

    else:
        print("Jogada inválida!")
        return False


# Verificar vitória
def verificar_vitoria(jogador):

    # Verificar linhas
    for i in range(0, 9, 3):

        if tabuleiro[i] == tabuleiro[i+1] == tabuleiro[i+2] == jogador:
            return True

    # Verificar colunas
    for i in range(3):

        if tabuleiro[i] == tabuleiro[i+3] == tabuleiro[i+6] == jogador:
            return True

    # Verificar primeira diagonal
    if tabuleiro[0] == tabuleiro[4] == tabuleiro[8] == jogador:
        return True

    # Verificar segunda diagonal
    if tabuleiro[2] == tabuleiro[4] == tabuleiro[6] == jogador:
        return True

    return False


# Verificar empate
def verificar_empate():

    for peca in tabuleiro:

        if peca == " ":
            return False

    return True


# Alternar jogador
def trocar_jogador(jogador):

    if jogador == "X":
        return "O"

    else:
        return "X"


# Execução principal do jogo
print("=== JOGO DA VELHA ===")

while jogo_ativo == True:

    mostrar_tabuleiro()

    print("Vez do jogador:", colorir_peca(jogador))

    entrada = input("Escolha uma posição de 1 a 9: ")

    if entrada not in "123456789" or len(entrada) != 1:
        print("Digite um número válido!")
        continue

    posicao = int(entrada) - 1

    if realizar_jogada(posicao, jogador) == True:

        if verificar_vitoria(jogador) == True:
            mostrar_tabuleiro()
            print("Vencedor:", colorir_peca(jogador))
            jogo_ativo = False

        elif verificar_empate() == True:
            mostrar_tabuleiro()
            print("Deu velha!")
            jogo_ativo = False

        else:
            jogador = trocar_jogador(jogador)

print("Fim de jogo!")

