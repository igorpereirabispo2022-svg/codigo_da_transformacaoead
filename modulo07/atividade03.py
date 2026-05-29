import random
import math

print("--- JOGO DA ADIVINHAÇÃO ---")
print("Estou pensando em um número entre 1 e 100. Tente adivinhar!")

# Gera um número aleatório entre 1 e 100
numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    palpite = int(input("\nDigite o seu palpite: "))
    tentativas += 1
    
    if palpite == numero_secreto:
        print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas.")
        break
    elif palpite < numero_secreto:
        print("O número secreto é MAIOR.")
    else:
        print("O número secreto é MENOR.")
        
    # Calculando a proximidade absoluta usando math
    distancia = math.fabs(numero_secreto - palpite)
    if distancia <= 5:
        print("🔥 Dica: Você está MUITO PERTO (diferença de 5 unidades ou menos)!")