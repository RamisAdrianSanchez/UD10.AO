numero = int(input("Introdueix un número menor de 100: "))

while numero >= 100 or numero < 0:
    print("Número incorrecte.")
    numero = int(input("Introdueix un número entre 0 i 99: "))

suma = 0
numero -= 4

while numero > 0:
    suma += numero ** 2
    numero -= 4

print("La suma dels quadrats és:", suma)
