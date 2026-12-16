def crear_llista_fitxer(nom_fitxer):
    fitxer = open(nom_fitxer, "r")
    llista = fitxer.read().split()
    fitxer.close()

    return llista

print(crear_llista_fitxer("Ex52.txt"))