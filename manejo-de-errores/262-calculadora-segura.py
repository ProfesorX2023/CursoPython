def pedir_float(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("⛔Número inválido, intenta otra vez")

def operar(a,b,op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    raise ValueError(f"Operador desconocido")

a = pedir_float("Primer número")
op = input("Operación: (+, -, *, /): ").strip()
b = pedir_float("Segundo número")

try:
    print(f"Resultado: {operar(a,b,op)}")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
except ValueError as e:
    print(f"Error: {e}")
