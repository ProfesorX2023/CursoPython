colegio = {
    "colegio":"Colegio Fibonacci",
    "ciudad": "Mixco",
    "cursos": ["Python","Robótica","Excel"],
    "director": {"nombre":"Luis Castillo","telefono":"4777-5555"}
}

print(colegio["cursos"][0])
print(colegio["director"]["nombre"])
colegio["cursos"].append("Django")
print(len(colegio["cursos"]),"cursos")