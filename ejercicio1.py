import random

# Generar número aleatorio
numero_correcto = random.randint(1, 10)

print("Estoy pensando en un número entre 1 y 10...")

adivinado = False

while not adivinado:
    intento = int(input("Adivina el número: "))

    if intento < numero_correcto:
        print("Demasiado bajo, intenta otra vez.")
    elif intento > numero_correcto:
        print("Demasiado alto, intenta otra vez.")
    else:
        print("¡Correcto! Ese era el número.")
        adivinado = True
