my_set = {1, 2, 3, 3, 4}
print(f"My set: {my_set}")

my_set.add(5)
print(f"My set after adding 5: {my_set}")
my_set.remove(2)
print(f"My set after removing 2: {my_set}")

print(f"Is 4 in my set? {'Yes' if 4 in my_set else 'No'}")


a = {1, 2, 3}
b = {3, 4, 5}
print(f"Union of a and b: {a | b}")
print(f"Union of a and b: {a.union(b)}")
print(f"Intersection of a and b: {a & b}")
print(f"Intersection of a and b: {a.intersection(b)}")
print(f"Difference of a and b: {a - b}")
print(f"Difference of a and b: {a.difference(b)}")