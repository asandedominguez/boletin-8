ficha1 = input("Dime la ficha: ")
ficha2 = input("Dime otra: ")
def encaja(ficha1,ficha2):
    ficha1 = ficha1.split(',')
    ficha2 = ficha2.split(',')
    valido = False
    for val1 in ficha1:
        for val2 in ficha2:
            if val1 == val2:
                valido = True
    return valido
print(encaja(ficha1,ficha2))