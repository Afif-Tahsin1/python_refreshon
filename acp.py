# Dictionary with some sample data
data = {
    "name": "Alice",
    "age": 25,
    "city": "Wonderland",
    "role": "Developer"
}

# Ask the user for the key
key = input("Enter the key you want to search for: ")

# Find the value safely
if key in data:
    print(f"The value for '{key}' is: {data[key]}")
else:
    print(f"Oops! The key '{key}' was not found in the dictionary.")
