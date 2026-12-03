datos = ["10","abc","0","5"]

for d in datos:
    try:
        resultado = 100 / int(d)
        print(f"100 / {10} = {resultado}")
    except (ValueError, ZeroDivisionError) as error:
        print(f"no se pudo con '{d}': {error}")