secreto = 7
palpite = int(input("Digite um número entre 1 e 10: "))

while palpite != secreto:
    print("errou")
    palpite = int(input("Digite um número entre 1 e 10: "))
print("Acertou!")
