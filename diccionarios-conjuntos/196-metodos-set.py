inscritos = {"Ana","Luis"}
inscritos.add("Marta")
print(inscritos)
inscritos.add("Ana")
print(inscritos)
inscritos.remove("Luis")
print(inscritos)
inscritos.discard("Pedro")

print(sorted(inscritos))
print("Marta" in inscritos)
print("Luis" in inscritos)