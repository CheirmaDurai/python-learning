def increment(x):
    counter = 0
    counter += 1
    print(counter)
    return x + 1

def multiply(x, y):
    '''Multiplies two numbers and returns the result.'''
    return x * y

print(increment(5))
print(increment(6))
print(increment(7))

print(multiply(3, 4))
print(help(multiply))