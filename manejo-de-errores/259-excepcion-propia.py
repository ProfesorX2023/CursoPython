class InventarioError(Exception):
    pass

def vender(existencia, cantidad):
    if cantidad > existencia:
        raise InventarioError(f"Solo hay {existencia} unidades")
    return existencia - cantidad

try:
    quedan = vender(3,5)
except InventarioError as e:
    print(f"No se pudo vender:", e)