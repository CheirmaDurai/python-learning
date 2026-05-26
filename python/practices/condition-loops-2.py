number = int(input("Enter the day number: "))

match number:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day number. Please enter a number between 1 and 7.")

a = int(input("Enter a number 1: "))
b = int(input("Enter a number 2: "))
operator = input("Enter an operator (+, -, *, /): ")
match operator:
    case "+":
        print(f"{a} + {b} = {a + b}")
    case "-":
        print(f"{a} - {b} = {a - b}")
    case "*":
        print(f"{a} * {b} = {a * b}")
    case "/":
        if b != 0:
            print(f"{a} / {b} = {a / b}")
        else:
            print("Error: Division by zero is not allowed.")
    case _:
        print("Invalid operator. Please enter one of +, -, *, /.")