# Pide el número de preguntas de un examen y las respuestas
# correctas. Muestra el porcentaje de aciertos con :.1%

preguntas = float(input("Ingresa el número de preguntas: "))
correctas = float(input("Ingresa el número de correctas: "))

porcentaje = correctas / preguntas

print(f"El porcentaje de aciertos es: {porcentaje:.1%}")