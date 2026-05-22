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
for i in range(1, 6):
    if i == 3:
        print(f"Passing current value of i: {i}")
        pass
    else:
        print(f"Current value of i: {i}")

