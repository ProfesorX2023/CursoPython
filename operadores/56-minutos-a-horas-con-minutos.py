#Escribe un programa que convierta 1000 minutos
#a oras y minutos usando // y %

minutos = 1000
horas = minutos // 60
minutos_restantes = minutos % 60

print(horas, "horas con ", minutos_restantes, "minutos")