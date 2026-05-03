filename = "test.txt"

try:
    with open(filename, "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("No permission")