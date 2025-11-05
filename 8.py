lista = [("Sande", "Adrian", "D")]
nueva_lista = []
def orden(lista,nueva_lista):
    for apellido, nombre, inicial in lista:
        cadena = f"{nombre} {inicial}. {apellido}"
        nueva_lista.append(cadena)
    print(nueva_lista)
orden(lista,nueva_lista)