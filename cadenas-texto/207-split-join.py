frase = "Aprender Python es divertido"
palabras = frase.split(" ")
print(palabras)
print(len(palabras),"palabras")

fecha = "15/09/2026"
dia, mes, anio = fecha.split("/")
print(dia,mes,anio)

registro = "Carlos;16;4to;88.5"
datos = registro.split(";")
print(datos)
print(float(datos[3])+5)