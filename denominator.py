amount = int(input("Enter the total number: "))
# 1000 tk notes needed
count_100 = amount // 1000
print(f"1000tk note needed = {count_100}")
# after calculating 1000 tk notes, amount remains
amount = amount % 1000 

count_500 = amount // 500
print(f"500 tk note needed = {count_500}")
#after calculating 500 tk notes, amount remains
amount = amount % 500 

count_200 = amount // 200
print(f"200tk note needed = {count_200}")
#after calculating 200 tk notes, amount remains
amount = amount % 200

count_100 = amount // 100
print(f"100tk note needed = {count_100}")
#after calculating 100 tk notes, amount remains
amount = amount % 100