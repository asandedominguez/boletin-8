def mensaje(nombres, p, n):
    for nombre in nombres[p:p+n]:
        print(f"estimado don/doña {nombre}")
lista_nombres = ("carlos", "alan", "ivan", "adrian", "marta", "martin")
mensaje(lista_nombres, 2, 4)