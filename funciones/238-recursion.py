def factorial(n):
    '''
    Calcular el factorial

    n!: 1x2x3x4x...n
    1!=1
    2!=1x2
    3!=1x2x3
    4!=1x2x3x4
    '''

    if n<=1:
        return 1
    return n * factorial(n-1)

print(factorial(5))
print(factorial(4))
print(factorial(7))