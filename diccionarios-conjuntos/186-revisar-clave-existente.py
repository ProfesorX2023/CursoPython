capitales = {"Guatemala":"Ciudad de Guatemala","Honduras":"Tegucigalpa"}

print("Honduras" in capitales)
print("Guatemala" in capitales)
print("Tegucigalpa" in capitales)
print("Ciudad de Guatemala" in capitales.values())

pais = "Belice"

if pais in capitales:
    print(capitales[pais])
else:
    print(f"No tengo la capital de ese {pais}")