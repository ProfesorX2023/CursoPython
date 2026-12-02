edad = 20
tiene_dpi = True
tiene_licencia = False


puede_votar = edad >= 18 and tiene_dpi
puede_manerjar = edad >= 18 and tiene_licencia
tiene_identificacion = tiene_dpi or tiene_licencia

print("¿Puede votar?", puede_votar)
print("¿Puede manejar?", puede_manerjar)
print("¿Tiene alguna identificación? ", tiene_identificacion)
print("¿Le falta la licencia? ", not tiene_licencia)