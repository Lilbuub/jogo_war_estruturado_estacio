"""um jogo simulando o WAR bem simplificado:"""

import random

print("Jogo WAR")

paises = ["Brasil", "Argentina", "Chile"]
conquistados = 0

while conquistados < len(paises):
    pais = random.choice(paises)
    print("Atacando", pais)
    if random.randint(0, 1) == 1:
        conquistados += 1
        print("Conquistou!\n")
    else:
        print("Perdeu!\n")

print("Ganhou o WAR!")