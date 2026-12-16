def hi_ha_duplicats(llista):
    if len(llista) != len(set(llista)):
        return True
    else:
        return False


print(hi_ha_duplicats([1, 2, 3, 4]))
print(hi_ha_duplicats([1, 2, 2, 4]))