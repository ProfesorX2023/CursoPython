def precio_con_descuento(precio, descuento=0.10):
    return precio * (1 - descuento)

print(precio_con_descuento(200))
print(precio_con_descuento(200,0.25))