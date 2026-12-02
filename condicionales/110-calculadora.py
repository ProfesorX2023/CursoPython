# Pide dos números y un operador (+ - * /). Muestra el
# resultado. Evita la división entre cero


numero_1 = float(input("Primer número: "))
operador = input("Operador: (+ - * /): ")
numero_2 = float(input("Segundo número: "))

match operador:
    case "+":
        print(f"Resutlado: {numero_1 + numero_2}")
    case "-":
        print(f"Resutlado: {numero_1 - numero_2}")
    case "*":
        print(f"Resutlado: {numero_1 * numero_2}")
    case "/":
        if numero_2 == 0:
            print("Error no se puede dividir entre cero")
        else:
            print(f"Resutlado: {numero_1 / numero_2:.2f}")
    case _:
        print("Operador invalido")
