def index_paraula(llista, paraula):
    if paraula in llista:
        return llista.index(paraula)
    else:
        return -1

paraules = ["abella", "casa", "cotxe", "gos", "taula"]

posicio = index_paraula(paraules, "gos")

if posicio != -1:
    print("La paraula gos es troba a la posició:", posicio)
else:
    print("La paraula no es troba a la llista")


posicio = index_paraula(paraules, "peu")

if posicio != -1:
    print("La paraula peu es troba a la posició:", posicio)
else:
    print("La paraula peu no es troba a la llista")