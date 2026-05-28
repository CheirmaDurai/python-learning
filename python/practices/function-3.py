lambda_square = lambda x: x * x

list_squares = lambda list_of_numbers: [x * x for x in list_of_numbers]

numbers = [1, 2, 3, 4, 5]
print(f"Squares of {numbers}: {list_squares(numbers)}")

print(lambda_square(20))