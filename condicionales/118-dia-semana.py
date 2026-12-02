# usa match para pedir un número del 1 al 7 y mostrar el día de la semana

dia = input("dia: ")

match dia:
    case "1":
        print("Lunes")
    case "2":
        print("Martes")
    case "3":
        print("Miercoles")
    case "4":
        print("Jueves")
    case "5":
        print("Viernes")
    case "6":
        print("Sábado")
    case "7":
        print("Domingo")
    case _:
        print("Dia no valido")




