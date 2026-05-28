import math
import requests

print(f"Square root of 144: {math.sqrt(144)}")

print(f"Sine of 90 degrees: {math.sin(math.radians(90))}")

response = requests.get("https://api.github.com")
print(f"Status code of the response: {response.status_code}")