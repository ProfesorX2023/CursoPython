try:
    edad = int(input("Edad: "))
    print(f"El próximo año tendrás {edad + 1}")
except ValueError:
    print("Esto no es un número entero")

print("El programa sigue funcionando")