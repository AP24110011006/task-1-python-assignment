# q3_shopping_cart.py

# Part A - Spot the Bug

def add_item(item, cart=[]):
    cart.append(item)
    return cart

print("Part A Output:")
print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))

# --------------------------------------------------

# Part B - Fixed Version

def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []

    cart.append(item)
    return cart

print("\nPart B Output:")
print(add_item_fixed("apple"))
print(add_item_fixed("banana"))

# --------------------------------------------------

# Part C - Shopping Cart Program

def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }

def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })

def update_price(price_tuple, new_price):
    # Tuples are immutable.
    # Attempting to modify a tuple element raises TypeError.
    price_tuple[0] = new_price

def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = total * (cart["discount"] / 100)

    return total - discount_amount

# Customer 1
cart1 = create_cart("Manikanth", discount=10)

add_to_cart(cart1, "Apple", 50, 2)
add_to_cart(cart1, "Milk", 60, 1)

# Customer 2
cart2 = create_cart("Rahul", discount=5)

add_to_cart(cart2, "Bread", 40, 2)
add_to_cart(cart2, "Eggs", 8, 12)

print("\nCustomer 1 Cart:")
print(cart1)
print("Final Total:", calculate_total(cart1))

print("\nCustomer 2 Cart:")
print(cart2)
print("Final Total:", calculate_total(cart2))

# Tuple Demonstration
prices = (100, 200, 300)

try:
    update_price(prices, 150)
except TypeError as e:
    print("\nTuple Error:", e)

# --------------------------------------------------
# Discussion Points
#
# 1. discount=0 is safe because integers are immutable.
#    cart=[] is dangerous because lists are mutable and shared.
#
# 2. Rebinding means assigning a variable to a new object.
#    Mutating means changing the existing object.
#
# 3. Mutable: list, dict, set
#    Immutable: tuple, str, int
#
# 4. When a list is passed to a function and modified,
#    the changes are visible outside because the same
#    list object is being modified.
# --------------------------------------------------