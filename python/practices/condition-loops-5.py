for i in range(1, 11):
    print(f"Current value of i: {i}")
    if i == 7:
        print("i is equal to 7, breaking the loop.")
        break

print("==========================")
for i in range(1, 11):
    if i == 5:
        print(f"Continue loop for the value of i: {i}")
        continue
    print(f"Current value of i: {i}")

print("==========================")

# Option 1
for i in range(1, 6):
    if i == 3:
        print(f"Passing current value of i: {i}")
        pass
    else:
        print(f"Current value of i: {i}")

# Option 2
for i in range(1, 6):
    match i:
        case 1:
            print(1)
        case 2:
            print(2)
        case 3:
            pass
        case 4:
            print(4)
        case 5:
            print(5)
        case _:
            print(f"Current value of i: {i}")

