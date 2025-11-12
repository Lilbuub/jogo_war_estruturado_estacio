"""jogo bem simplificado com base no free-fire utilizando apenas python"""

import random

print("Free Fire bem simples")

vida = 100
inimigo = 100

print("Você e o inimigo estão prontos para lutar!")

while vida > 0 and inimigo > 0:
    ataque = random.randint(10, 30)
    dano = random.randint(5, 25)
    inimigo -= ataque
    vida -= dano
    print(f"Você deu {ataque} de dano e levou {dano} de dano.")
    print(f"Sua vida: {vida} | Vida do inimigo: {inimigo}\n")

if vida > inimigo:
    print("Você venceu!")
else:
    print("Você perdeu!")