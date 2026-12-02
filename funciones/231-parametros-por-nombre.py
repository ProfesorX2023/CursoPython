def crear_usuario(nombre, edad, pais="Guatemala", activo=True):
    return {"nombre":nombre,"edad":edad,"pais":pais, "activo":activo}

print(crear_usuario("Lucia",15))
print(crear_usuario(edad=30,nombre="Oscar",activo=True))
print(crear_usuario("Ana",22,pais="Honduras"))