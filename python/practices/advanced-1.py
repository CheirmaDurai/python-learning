import time

def logger(func):
    def wrapper():
        print(f"Function is being called: {func.__name__}")
        func()
        print(f"{func.__name__} execution completed.")
    return wrapper

def timer(func):
    def wrapper():
        start_time = time.time()
        func()
        end_time = time.time()
        print(f"Execution time: {end_time - start_time:.4f} seconds")
    return wrapper

@logger
def say_hello():
    print("Hello, World!")

@timer
def sum():
    total = 0
    for i in range(1, 1000000):
        total += i
    print(f"Sum of numbers from 1 to 999999: {total}")

say_hello()
sum()