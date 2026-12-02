'''
Tienes una lista de correos repetidos. Crea una lista nueva sin repetidos que conserve el orden original
'''

correos = ["ana@gt.com", "luis@gt.com", "ana@gt.com", "rosa@gt.com", "luis@gt.com"]

unicos = []

for correo in correos:
    if correo not in unicos:
        unicos.append(correo)

print(unicos)
print(f"Se eleminaron {len(correos) - len(unicos)} repetidos")