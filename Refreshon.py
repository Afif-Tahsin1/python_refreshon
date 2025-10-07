total_rows = int(input("Enter the total number of rows: "))

for row in range(1, total_rows + 1):
    for col in range (1, total_rows + 1):
        print("$", end = "")
    print()

for row in range(1, total_rows + 1):
    for col in range(1, row + 1):
        print("$", end = "")
    print()

value = 1
for row in range(1, total_rows + 1):
    for col in range(1, row + 1):
        print(value, end = " ")
        value+=1
    print()