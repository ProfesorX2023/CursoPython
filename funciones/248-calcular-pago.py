'''
    Escribe calcular_pago(horas, pago_hora = 25, extras = 1.25)
    Las horas arriba de 40 se pagan multiplicadas por extra. Llámala
    con y sin argumentos por nombre
'''

def calcular_pago(horas, pago_hora=25, extras=1.25):
    if horas <= 40:
        return horas * pago_hora
    normal = 40 * pago_hora
    horas_extra = horas - 40
    pago_extra = horas_extra * pago_hora * extras
    return normal + pago_extra

print(calcular_pago(45))
print(calcular_pago(45, pago_hora=30, extras=2))
print(calcular_pago(horas=38))