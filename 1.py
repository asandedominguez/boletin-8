lista = input("Dame una tupla: ")
def orden(lista):
    lista = lista.split(',')
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            print("La lista no está en orden de menor a mayor")
            return
        print("La lista está en orden de menor a mayor")
orden(lista)