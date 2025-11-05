lista = [1,2,3,4,5,6,7,8,9]
def numeros (n):
    if n == 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
for n in lista:
    if numeros(n):
        print(f"{n} es primo ")
    else:
        print(f"{n} no es primo")
numeros(lista)