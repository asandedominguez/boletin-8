def plegar_texto(texto, max_len):
    palabras = texto.split()
    lineas = []
    linea_actual = ""

    for palabra in palabras:
        if len(linea_actual) + len(palabra) + (1 if linea_actual else 0) > max_len:
            lineas.append(linea_actual)
            linea_actual = palabra
        else:
            if linea_actual:
                linea_actual += " " + palabra
            else:
                linea_actual = palabra
    if linea_actual:
        lineas.append(linea_actual)

    return lineas
texto = "Escribir unha función que reciba un texto e unha lonxitude e devolva unha lista de cadeas."
resultado = plegar_texto(texto, 20)
for linea in resultado:
    print(linea)