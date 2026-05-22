a = "Hello"
b = a

print(id(a))  # Memory address of a
print(id(b))  # Memory address of b (same as a)

a += " World"  # This creates a new string object and assigns it to a
print(id(a))  # Memory address of a (different from before)
print(id(b))  # Memory address of b (still the same as before)

my_list = [1, 2, 3]
another_list = my_list

print(id(my_list))  # Memory address of my_list
print(id(another_list))  # Memory address of another_list (same as my_list)

my_list.append(4)  # This modifies the existing list object
print(id(my_list))  # Memory address of my_list (still the same)
print(id(another_list))  # Memory address of another_list (still the same as my_list)