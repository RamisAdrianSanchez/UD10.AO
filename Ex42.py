numero = int(input("Introdueix un número (1 - 900000): "))

while numero < 1 or numero > 900000:
    print("Número incorrecte.")
    numero = int(input("Introdueix un número entre 1 i 900000: "))

quantitat = len(str(numero))

print("El número té", quantitat, "dígits.")