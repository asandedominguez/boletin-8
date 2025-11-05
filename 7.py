lista = [1,2,3,4,5,6,7,8,9,10]
numero = 5
mas = []
menos = []
multiplo = []
igual = []
def numeros (lista,numero):
    for i in lista:
        if i > numero:
            mas.append(i)
        if i < numero:
            menos.append(i)
        if i % numero == 0:
            multiplo.append(i)
        if i == numero:
            igual.append(i)
    print(mas)
    print(menos)
    print(igual)
    print(multiplo)
numeros(lista,numero)