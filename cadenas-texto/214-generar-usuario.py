'''
    A partir del nombre completo, genera un usuario
    con la inicial del nombre, el primer apellido completo
    y los últimos dos d;igitos del año de nacimiento,
    todo en minúsculas y sin tíldes
'''

nombre_completo = input("Nombre completo: ").strip().lower()
anio = input("Año de nacimiento: ").strip()

partes = nombre_completo.split()
usuario = partes[0][0] + partes[1] + anio[-2:]

tildes = {
    "á":"a",
    "é":"e",
    "í":"i",
    "ó":"o",
    "ú":"u",
}

for con_tilde, sin_tilde in tildes.items():
    usuario = usuario.replace(con_tilde, sin_tilde)

print("Usuario sugerido: ", usuario)