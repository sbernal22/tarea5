def es_primo(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True
while True:
    numero = int(input("Ingresa un número entero o un 0 para salir: "))
    if numero == 0:
        break
    if es_primo(numero):
        print("Es primo")
    else:
        print("No es primo")