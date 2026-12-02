config = {"volumen":50,"idioma":"es"}
cambios = {"volumen":80,"tema":"oscuro"}

config.update(cambios)
print(config)

visitas = {}
visitas.setdefault("inicio",0)
print(visitas)
visitas["inicio"] += 1
print(visitas)