numbers = [1, 2, 3, 4, 5, 6, 7, 8, 5, 3, 9, 10]

print(f"Numbers: {numbers}")

for i in range(len(numbers)):
    print(f"Index: {i}, Value: {numbers[i]}")

unique_numbers = list(set(numbers))
print(f"Unique numbers: {unique_numbers}")
for i in range(len(unique_numbers)):
    print(f"Index: {i}, Value: {unique_numbers[i]}")

products = {"product1": 10.99, "product2": 50.49, "product3": 20.00}
max_product = max(products, key=products.get)
print(f"Product with highest price: {max_product}")

products_new = {"product_new1": 10.99, "product_new2": 50.49, "product_new3": 20.00}

products.update(products_new)
# overall_products = {**products, **products_new}
print("\nOverall products:")
for key, value in products.items():
    print(f"{key.capitalize()}: {value}")