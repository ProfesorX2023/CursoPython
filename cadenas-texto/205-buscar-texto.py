correo = "ana.lopez@academiafibonacci.com.gt"

print("@" in correo)
print(correo.find("@"))
print(correo.find("#"))
print(correo.count("."))
print(correo.startswith("ana"))
print(correo.endswith("gt"))

arroba = correo.find("@")
print("Usuario:",correo[:arroba])
print("Dominio",correo[arroba + 1:])