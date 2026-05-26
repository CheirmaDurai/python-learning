number = int(input("Enter a multiplication table number: "))
for i in range(1, 11):
    print(f"{i:02} x {number} = {i * number}")

sum = 0
for i in range(1, 101):
    sum += i
print(f"Sum of the numbers from 1 to 100: {sum}")


number_of_lines = int(input("Enter the number of lines for the pattern: "))
for i in range(1, number_of_lines + 1):
    print(i * "*")