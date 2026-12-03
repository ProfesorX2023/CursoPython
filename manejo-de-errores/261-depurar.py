def promedio_aprobados(notas):
    suma = 0
    cantidad = 0
    for n in notas:
        if n >= 60: # error de lógica: debería ser >=
            suma += n
            cantidad += 1
        #print(f"DEBUG n={n} suma={suma} cantidad={cantidad}")
    return suma / cantidad

print(promedio_aprobados([60,80,45]))