# Pide la edad de una persona y muestra si es niñó (0 - 12), adolescente(13 - 17), adulto (18-59)
# o aduto mayor (60 o más)


edad = int(input("digite su edad: "))

if edad <= 12:
    print("Niño")
elif edad <= 17:
    print("Adolescente")
elif edad <= 59:
    print("Adulto")
else:
    print("Audlto mayor")