def calcular_imc(peso, estatura):
    '''Calcula el índice de masa corporal

    peso: peso en kilogramos
    estatura: estatura en metros
    Devuelve el IMV redondeado a 1 decimal
    '''
    return round(peso/estatura **2, 1)

print(calcular_imc(70, 1.75))
help(calcular_imc)