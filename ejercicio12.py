def promedio_ponderado(notas, pesos):
    pomedio_ponderado=0;
    for i in range(0, len(notas)):
        pomedio_ponderado += notas[i]*pesos[i]
    return pomedio_ponderado
pesos=[]
notas=[]
for i in range(0,3):
    notas.append(float(input(f"Ingrese la nota {i+1}: ")))
    pesos.append(float(input(f"Ingrese el peso de la nota {i+1}: ")))
print(promedio_ponderado(notas, pesos))
