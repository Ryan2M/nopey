# Store Inventory
store = {
    "milk": 120,
    "bread": 90,
    "rice": 250,
    "sugar": 200,
    "eggs": 300,
    "soap": 180,
    "toothpaste": 150,
    "cooking oil": 450,
    "flour": 160,
    "juice": 250
}

# Out of Stock Items
out_of_stock = ["sugar", "juice"]

# Welcome message
print("Welcome to the Grocery Store!")
print("Available items in the store:", store)

# Get user budget
while True:
    try:
        budget = int(input("Enter your budget in KSh: "))
        if budget <= 0:
            print("Please enter a positive amount.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter a number.")

# Get user shopping list
user_input = input("Enter items to buy separated by commas: ")
shopping_list = [item.strip().lower() for item in user_input.split(",")]

# Initialize tracking
remaining_budget = budget
total_spent = 0
items_bought = []

# Filter out invalid or out-of-stock items first
valid_items = []
for item in shopping_list:
    if item not in store:
        print(f"{item} is not available in the store.")
    elif item in out_of_stock:
        print(f"Sorry, {item} is out of stock. Skipping...")
    else:
        valid_items.append(item)

# Smart shopping: Try buying as many affordable items as possible
# Loop until nothing more can be bought
while True:
    bought_something = False
    for item in valid_items[:]:  # use a copy of the list
        price = store[item]
        if price <= remaining_budget:
            print(f"Buying {item}... {price}")
            items_bought.append((item, price))
            total_spent += price
            remaining_budget -= price
            valid_items.remove(item)
            bought_something = True
    if not bought_something:
        break  # Nothing left that can be bought

# Output summary
print("\nShopping Receipt:")
for item, price in items_bought:
    print(f"- {item.capitalize()}: KSh {price}")

print(f"\nTotal spent: KSh {total_spent}")
print(f"Remaining budget: KSh {remaining_budget}")

# Anything left unbought?
if valid_items:
    print("Could not afford:", valid_items)
