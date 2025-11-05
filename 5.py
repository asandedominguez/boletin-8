def mensaje(nombres):
    for nombre in nombres:
        if nombre[1] == "h":
            print(f"Hola don {nombre[0]}")
        elif nombre[1] == "m":
            print(f"Hola doña {nombre[0]}")
lista_nombres = (("carlos","h"), ("alan","h"), ("ivan","h"), ("adrian","h"), ("marta","m"), ("martin","h"))
mensaje(lista_nombres)