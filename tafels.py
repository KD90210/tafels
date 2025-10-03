import random

def tafel_oefenen():
    print("=== Tafels oefenen ===")
    tafel = int(input("Welke tafel wil je oefenen? "))

    score = 0

    for i in range(1, 11):
        getal = random.randint(1, 10)
        juist = tafel * getal

        antwoord = int(input(f"{i}. Wat is {tafel} x {getal}? "))

        if antwoord == juist:
            print("✅ Goed!")
            score += 1
        else:
            print(f"❌ Fout. Het juiste antwoord is {juist}.")

    print("\n=== Resultaat ===")
    print(f"Je hebt {score} van de 10 goed!")

# Start het programma
tafel_oefenen()
