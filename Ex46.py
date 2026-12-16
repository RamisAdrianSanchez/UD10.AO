num = int(input("Introdueix un número: "))
parells = []

while num > 0:
    digit = num % 10

    if digit % 2 == 0:
        parells.append(digit)

    num = num // 10

print("Els dígits parells són:", parells)