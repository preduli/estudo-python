import random

vida_monstro = 100
vida_jogador = 100

while vida_monstro > 0 and vida_jogador > 0:
    input("Pressione Enter para atacar o monstro...")
    dano_jogador = random.randint(10, 25)
    vida_monstro -= dano_jogador
    print(f"Você atacou o monstro! Vida do monstro: {vida_monstro}")
    
    if vida_monstro > 0:
        dano_monstro = random.randint(10, 20)
        vida_jogador -= dano_monstro
        print(f"O monstro atacou você! Vida do jogador: {vida_jogador}")

if vida_monstro <= 0:
    print("Parabéns! Você derrotou o monstro!")
else:
    print("Você foi derrotado pelo monstro. Tente novamente!")
