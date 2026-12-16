import random
def hi_ha_duplicats(llista):
    return len(llista) != len(set(llista))


def llista_20_elements():
    llista = []

    for i in range(20):
        llista.append(random.randint(1, 100))

    return llista

llista = llista_20_elements()

print(llista)

if hi_ha_duplicats(llista):
    print("Hi ha elements duplicats")
else:
    print("No hi ha elements duplicats")