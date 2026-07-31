# IMPORTANDO MÓDULO E DANDO ESCOLHA EXIBINDO ESCOLHA AO PLAYER:
from random import randint
player = str(input("Pedra, Papel ou Tesoura: ")).strip().capitalize()
computer = randint(1,3)

# CLASSIFICANDO PERDAS GANHOS E EMPATES:
perda = computer == 1 and player == "Tesoura" or computer == 2 and player == "Pedra" or computer == 3 and player == "Papel"
ganho = computer == 1 and player == "Papel" or computer == 2 and player == "Tesoura" or computer == 3 and player == "Pedra"
empate = computer == 1 and player == "Pedra" or computer == 2 and player == "Papel" or computer == 3 and player == "Tesoura"

# NOMEANDO ESCOLHA DE COMPUTADOR:
escolha = "nada"
if computer == 1:
    escolha = "Pedra"
elif computer == 2:
    escolha = "Papel"
elif computer == 3:
    escolha = "Tesoura"

# EXIBINDO RESULTADO COM CORES::
if perda:
    print(f"{player} X {escolha} \n \033[1;31mVOCÊ PERDEU!\033[m")
elif empate:
    print(f"{player} X {escolha} \n \033[1;33mEMPATE!\033[m")
elif ganho:
    print(f"{player} X {escolha} \n \033[1;32mVOCÊ GANHOU!\033[m")
else:
    print("\033[1;31mDIGITE UM COMANDO VÁLIDO!\033[m")
