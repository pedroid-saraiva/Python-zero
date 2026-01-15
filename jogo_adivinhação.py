import random

numero_secreto = random.randint(1, 10)
tentativas = 0

print("🎮 Bem-vindo ao Jogo de Adivinhação!")
print("Tente adivinhar o número entre 1 e 10")

while True:
    chute = int(input("Digite um número: "))
    tentativas += 1

    if chute == numero_secreto:
        print("🎉 Parabéns! Você acertou!")
        print(f"Você tentou {tentativas} vezes.")
        break
    elif chute < numero_secreto:
        print("⬇️ Muito baixo!")
    else:
        print("⬆️ Muito alto!")
