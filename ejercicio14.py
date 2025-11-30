def agregar_estudiante(diccionario):
    nombre = input("Ingresa el nombre del estudiante: ")
    nota = float(input("Ingresa la nota (0-20): "))
    while nota < 0 or nota > 20:
        print("Nota incorrecta")
        nota = float(input("Ingresa la nota (0-20): "))
    diccionario[nombre] = nota
def mostrar_estudiantes(diccionario):
    if len(diccionario) == 0:
        return
    for nombre, nota in diccionario.items():
        print(f"{nombre}: {nota}")
def estudiante_nota_maxima(diccionario):
    if len(diccionario) == 0:
        return
    nota_maxima = 0
    mejor_estudiante = ""
    for nombre, nota in diccionario.items():
        if nota>nota_maxima:
            nota_maxima = nota
            mejor_estudiante = nombre
    print(f"{mejor_estudiante}: {nota_maxima}")
def calcular_promedio(diccionario):
    if len(diccionario) == 0:
        return
    suma = 0
    for nota in diccionario.values():
        suma += nota
    promedio = suma / len(diccionario)
    print(f"Promedio: {promedio}")