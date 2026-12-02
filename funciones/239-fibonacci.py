def fibonacci(n):
    '''

    1,1,2,3,5,8,13,...
    '''

    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print([fibonacci(i) for i in range(12)])