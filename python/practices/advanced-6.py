from functools import reduce

def cube(x):
    return x * x * x

numbers = list(range(1, 11))
print(numbers)
print(f"Map: Cubes of {numbers}: {list(map(cube, numbers))}")
print(f"Filter: Even numbers from 1 to 10: {list(filter(lambda x: x % 2 == 0, numbers))}")
print(f"Reduce: Product of numbers from 1 to 10: {reduce(lambda x, y: x * y, numbers)}")