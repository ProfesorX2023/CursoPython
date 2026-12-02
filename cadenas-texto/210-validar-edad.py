edad = input("Edad: ").strip()

while not edad.isdigit():
    print("Escribe solo números, sin letras ni signos.")
    edad = input("Edad: ").strip()

edad = int(edad)
print(f"En 10 años tenrás {edad + 10}")