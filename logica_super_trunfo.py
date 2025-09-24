import random

# =============================
# DESAFIO LÓGICA SUPER TRUNFO
# =============================

# Cada carta é representada por um dicionário
carta1 = {"nome": "Dragão", "força": 95, "velocidade": 70, "inteligência": 60}
carta2 = {"nome": "Fênix", "força": 80, "velocidade": 85, "inteligência": 90}

# Mostra as cartas
print("===== CARTAS =====")
print(f"Carta 1: {carta1['nome']} -> Força: {carta1['força']}, Velocidade: {carta1['velocidade']}, Inteligência: {carta1['inteligência']}")
print(f"Carta 2: {carta2['nome']} -> Força: {carta2['força']}, Velocidade: {carta2['velocidade']}, Inteligência: {carta2['inteligência']}")

# Jogador escolhe um atributo
atributo = input("\nEscolha o atributo para comparar (força, velocidade ou inteligência): ").lower()

# Verifica se o atributo existe
if atributo in carta1 and atributo in carta2:
    print(f"\nComparando o atributo {atributo.upper()}...")
    print(f"{carta1['nome']}: {carta1[atributo]}  x  {carta2['nome']}: {carta2[atributo]}")

    if carta1[atributo] > carta2[atributo]:
        print(f"\n🏆 {carta1['nome']} venceu!")
    elif carta1[atributo] < carta2[atributo]:
        print(f"\n🏆 {carta2['nome']} venceu!")
    else:
        print("\n🤝 Empate!")
else:
    print("\nAtributo inválido. Tente novamente.")
