# Pide un  año y muestra si es biciesto usando if
# y la regla de la lección 3

anio = int(input("Ingrese el año: "))

if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    print(anio,"Es un año biciesto")