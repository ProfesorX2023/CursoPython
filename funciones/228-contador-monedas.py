def contar_monedas(monedas, quetzales):
    if monedas < 0 or quetzales < 0:
        return "Datos invalidos"
    if monedas > quetzales:
        return "No alcanza, Faltan" + str(quetzales-monedas)
    if quetzales == monedas:
        return "Exacto, no sobra nada"
    return "Alcanza, sobran Q" + str(monedas - quetzales)

for monedas, quetzales in [(10,7),(5,5),(3,8),(-2,4)]:
    print(monedas, quetzales, "->", contar_monedas(monedas, quetzales))