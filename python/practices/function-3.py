square = lambda x: x * x

print(square(20))

numbers = [1, 2, 3, 4, 5]
print(f"Squares of {numbers}: {list(map(square, numbers))}")