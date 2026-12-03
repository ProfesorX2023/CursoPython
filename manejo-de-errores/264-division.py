'''
    Pide dos números enteros y muestra su división. Manejala
    ValueError y ZeroDivisoError con mensajes distintos
'''

try:
    numero1 = float(input("Introduce un numero: "))
    numero2 = float(input("Introduce otro numero: "))
    division = numero1 / numero2
    print(division)
except ZeroDivisionError:
    print("No se puede dividir entre cero")
except ValueError:
    print("Debes utilizar solo números")

