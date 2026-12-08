
import os

path = os.path.join("data", "missing.txt")

try:
    with open(path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: 'missing.txt' was not found. Please check the file path and try again.")

