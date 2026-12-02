def mostrar_ficha(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

mostrar_ficha(nombre="Rocio", curso="Python",nota=97)
mostrar_ficha(nombre="Juan",curso="Javascript",nota=98,activo=True)