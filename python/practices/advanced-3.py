class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def description(cls):
        return f"This is a utility class for math operations."

math = MathUtils()
print(math.add(2, 3))  # Output: 8
print(math.description())  # Output: This is a utility class for math operations.

print(MathUtils.add(5, 3))  # Output: 8
print(MathUtils.description())  # Output: This is a utility class for math operations.