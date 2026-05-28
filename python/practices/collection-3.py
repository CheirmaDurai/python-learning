coordinates = (10, 20)
print(f"Coordinates: {coordinates}")
for i in coordinates:
    print(f"Value: {i}")

coordinates = list(coordinates)
coordinates[0] = 50
coordinates = tuple(coordinates)
print(f"Updated coordinates: {coordinates}")