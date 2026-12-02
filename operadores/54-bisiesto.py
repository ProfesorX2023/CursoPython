# Un año bisiesto, es bisiesto si es divisible entre 4 y no entre 100, o si no es divisible entre 400
# Calcula si 2024, 1900 y 2000 son bisiesto

anio = 2024
bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, " es bisiesto ", bisiesto)

anio = 1900
bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, " es bisiesto ", bisiesto)

anio = 2000
bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, " es bisiesto ", bisiesto)