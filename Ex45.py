num = int(input("Introdueix un número: "))
suma = 0

while num > 0:
    digit = num % 10
    suma = suma + digit
    num = num // 10

print("La suma dels dígits és:", suma)

if suma % 2 == 0:
    print("La suma és parell")
else:
    print("La suma és senar")