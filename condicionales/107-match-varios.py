mes = int(input("Ingrese el numero de mes: "))


match mes:
    case 12 | 1 | 2:
        print("Temporada fresca")
    case 3 | 4:
        print("Temporada seca y calurosa")
    case 5 | 6 | 7 | 8 | 9 | 10:
        print("Temporada de lluvia")
    case 11:
        print("Fin de lluvias")
    case _:
        print("Mes inválido")