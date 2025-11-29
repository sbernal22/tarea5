while True:
    n = int(input("Ingrese un número positivo o un 0 para salir: "))
    if n==0:
        break
    if n < 0:
        print("Ingrese un número positivo")
        continue
    suma = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            suma += i
    print("La suma es: ", suma)