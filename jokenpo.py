import random

pedra = """
   _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

papel = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

tesoura = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

print("Bem-vindo ao jogo de Pedra, Papel e Tesoura!")

while True:
    escolha = int(input("Escolha uma das opções: Digite 0 para Pedra, 1 para Papel e 2 para Tesoura\n"))

    escolha_maquina = random.randint(0, 2)

    if escolha == 0 and escolha_maquina == 0:
        print("Sua escolha: \n")
        print(f"{pedra}\n")
        print("Escolha da máquina: \n")
        print(f"{pedra}\n")
        print("Empate!\n")

    elif escolha == 0 and escolha_maquina == 1:
        print("Sua escolha: \n")
        print(f"{pedra}\n")
        print("Escolha da máquina: \n")
        print(f"{papel}\n")
        print("Você Perdeu!\n")

    elif escolha == 0 and escolha_maquina == 2:
        print("Sua escolha: \n")
        print(f"{pedra}\n")
        print("Escolha da máquina: \n")
        print(f"{tesoura}\n")
        print("Você Ganhou!\n")

    elif escolha == 1 and escolha_maquina == 0:
        print("Sua escolha: \n")
        print(f"{papel}\n")
        print("Escolha da máquina: \n")
        print(f"{pedra}\n")
        print("Você Ganhou!\n")

    elif escolha == 1 and escolha_maquina == 1:
        print("Sua escolha: \n")
        print(f"{papel}\n")
        print("Escolha da máquina: \n")
        print(f"{papel}\n")
        print("Empate!\n")

    elif escolha == 1 and escolha_maquina == 2:
        print("Sua escolha: \n")
        print(f"{papel}\n")
        print("Escolha da máquina: \n")
        print(f"{tesoura}\n")
        print("Você Perdeu!\n")

    elif escolha == 2 and escolha_maquina == 0:
        print("Sua escolha: \n")
        print(f"{tesoura}\n")
        print("Escolha da máquina: \n")
        print(f"{pedra}\n")
        print("Você Perdeu!\n")

    elif escolha == 2 and escolha_maquina == 1:
        print("Sua escolha: \n")
        print(f"{tesoura}\n")
        print("Escolha da máquina: \n")
        print(f"{papel}\n")
        print("Você Ganhou!\n")

    elif escolha == 2 and escolha_maquina == 2:
        print("Sua escolha: \n")
        print(f"{tesoura}\n")
        print("Escolha da máquina: \n")
        print(f"{tesoura}\n")
        print("Empate!\n")

    else:
        print("Numero errado")

    novamente = input("Você quer jogar novamente? Digite S para sim ou N para não: ")

    if novamente.upper() == "N":
        print("Obrigado por jogar!")
        break