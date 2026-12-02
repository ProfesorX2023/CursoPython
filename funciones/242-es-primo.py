'''
    escribe es_primo(n) que devuelva True o False, y úsala
    para listar los primos menores que 50
'''

def es_primo(n):
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True

primos = [n for n in range(50) if es_primo(n)]
print(primos)