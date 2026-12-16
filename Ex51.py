def elimina_duplicats(llista):
    nova_llista = []

    for element in llista:
        if element not in nova_llista:
            nova_llista.append(element)

    return nova_llista


llista = [1, 2, 3, 2, 4, 1, 5]

print(elimina_duplicats(llista))