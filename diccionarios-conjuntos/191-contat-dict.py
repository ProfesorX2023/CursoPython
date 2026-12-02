votos = ["Ana","Luis","Ana","Marta","Luis","Ana","Marta","Ana"]
conteo = {}

for candidato in votos:
    conteo[candidato] = conteo.get(candidato,0)+1

print(conteo)

for candidtado, total in conteo.items():
    print(f"{candidtado:<6}: {'🌐'*total} {total}")