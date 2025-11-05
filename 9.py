lista = [(1,1,1,3,5,1,1,3,3)]
def Empaquetar(lista):
    numeros = lista[0]
    resultado = []
    actual = numeros[0]
    contador = 1
    for numero in numeros[1:]:
        if numero == actual:
            contador += 1
        else:
            resultado.append((actual, contador))
            actual = numero
            contador = 1
    resultado.append((actual, contador))
    print(resultado)
Empaquetar(lista)