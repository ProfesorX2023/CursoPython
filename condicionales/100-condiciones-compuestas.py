edad =  int(input("Ingrese su edad: "))
tiene_entrada = input("Ingrese si tiene_entrada: (s/n)") == "s"

if edad >= 18 and tiene_entrada:
    print("Puede entrar al concierto")
elif edad >= 18 and not tiene_entrada:
    print("Debe comprar su entrada en taquilla")
else:
    print("Solo mayores de edad")