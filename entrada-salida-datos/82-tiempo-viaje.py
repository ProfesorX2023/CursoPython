# Pide la distrancia en kilometros y la velocidad promedio
# en km/h. Muestra el tiempo de viaje en horas y minutos

distancia = float(input("Distancia en (km): "))
velocidad = float(input("Velocidad en (km/h): "))

minutos_totales = round(distancia / velocidad * 60)
horas =  minutos_totales // 60

minutos = minutos_totales % 60

print(f"Tiempo estimado: {horas} h {minutos:02} min")