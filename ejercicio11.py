def contar_vocales(texto):
    texto = texto.lower()
    contador_a=0
    contador_e=0
    contador_i=0
    contador_o=0
    contador_u=0
    for letra in texto:
        if letra == 'a':
            contador_a += 1
        elif letra == 'e':
            contador_e += 1
        elif letra == 'i':
            contador_i += 1
        elif letra == 'o':
            contador_o += 1
        elif letra == 'u':
            contador_u += 1
    total = contador_a + contador_e + contador_i + contador_o + contador_u
    return total, contador_a, contador_e, contador_i, contador_o, contador_u
print(contar_vocales("Abecedario"))