def argument_packing(category, *args, **kwargs):
    print(f"Category: {category}")
    print("Positional arguments:")
    print(f"Positional argument type: {type(args)}")
    for arg in args:
        print(arg)
    
    print("\nKeyword arguments:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

def list_argument_unpacking(first, second, third):
    print(f"first: {first}")
    print(f"second: {second}")
    print(f"third: {third}")


def dict_argument_unpacking(type, fruits = None, fruit1 = None, fruit2 = None):
    print(f"fruits: {fruits}")
    print(f"fruit1: {fruit1}")
    print(f"fruit2: {fruit2}")
    print(f"type: {type}")

argument_packing('fruits', 'apple', 'banana', 'cherry', fruit1='orange', fruit2='grape')
dict_argument_unpacking(**{'fruits': ['apple', 'banana', 'cherry'], 'fruit1': 'orange', 'fruit2': 'grape'}, type='-------fruits')
list_argument_unpacking(*[1, 2, 3]) # List unpacking example
list_argument_unpacking(*(4, 5, 6)) # Tuple unpacking example

