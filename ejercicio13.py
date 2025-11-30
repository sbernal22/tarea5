def es_primo(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True
def primos_en_rango(inicio, fin):
    lista_primos = []
    for i in range(inicio, fin + 1):
        if es_primo(i):
            lista_primos.append(i)
    return lista_primos
print(primos_en_rango(5, 11))