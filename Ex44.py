num = int(input("Introdueix un número entre 1 i 20: "))

if num >= 1 and num <= 20:
    for i in range(1, 11):
        print("{} x {} = {}".format(num, i, num * i))
else:
    print("El número ha d'estar entre 1 i 20")