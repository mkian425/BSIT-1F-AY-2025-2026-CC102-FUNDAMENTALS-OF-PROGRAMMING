# Initialize an empty list
my_list = []

# Step 1: Use a for loop and range to create a list from 1 to 9
for i in range(1, 10):
    my_list.append(i)

# Output the original state
print(f"Original list: {my_list}")
print(f"Length of list: {len(my_list)}")
print()

# Step 2: Logic to ensure unique elements (as requested by the snippet)
# We use a while-style approach within the flow to check elements
y = 0
while y < len(my_list):
    x = y + 1
    while x < len(my_list):
        if my_list[y] == my_list[x]:
            del my_list[x]
        else:
            x = x + 1
    y = y + 1

print("The list with unique elements only.")
print(my_list)