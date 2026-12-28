cart = [
    {"name": "Laptop", "price": 55000, "quantity": 1, "category": "electronics"},
    {"name": "Headphones", "price": 2500, "quantity": 2, "category": "electronics"},
    {"name": "Notebook", "price": 120, "quantity": 5, "category": "stationery"},
    {"name": "Pen Set", "price": 80, "quantity": 10, "category": "stationery"},
    {"name": "T-Shirt", "price": 600, "quantity": 3, "category": "clothing"}
]
def calculate_item_total(price, quantity):
    return price * quantity

def apply_category_discount(item_total, category):

    if category == "electronics":
        discount = item_total * 10 / 100

    elif category == "clothing":
        discount = item_total * 15 / 100

    elif category == "stationery":
        discount = item_total * 5 / 100

    else:
        discount = 0

    discounted_total = item_total - discount

    return discounted_total

def calculate_cart_total(cart):

    item_totals = []
    grand_before = 0
    grand_after = 0

    for item in cart:

        price = item["price"]
        quantity = item["quantity"]
        category = item["category"]

        item_total = calculate_item_total(price, quantity)

        discounted_total = apply_category_discount(
            item_total, category
        )

        item_totals.append(discounted_total)

        grand_before += item_total
        grand_after += discounted_total

    return item_totals, grand_before, grand_after

def apply_bulk_discount(grand_total):

    if grand_total >= 50000:
        discount_percentage = 5

    elif grand_total >= 20000:
        discount_percentage = 3

    else:
        discount_percentage = 0

    discount_amount = grand_total * discount_percentage / 100

    final_total = grand_total - discount_amount

    return discount_percentage, discount_amount, final_total

def print_bill(cart, item_totals, grand_before,
               grand_after, final_total,
               discount_percentage, discount_amount):

    print("===== SHOPPING BILL =====")

    for i in range(len(cart)):

        item = cart[i]

        print(
            f"{item['name']} x{item['quantity']} "
            f"@ {item['price']} = {item_totals[i]:.1f}"
        )

    print("--------------------------------")

    print(f"Grand Total (before discount): {grand_before}")
    print(f"Grand Total (after category discount): {grand_after:.1f}")

    print(
        f"Bulk Discount ({discount_percentage}%): "
        f"{discount_amount:.1f}"
    )

    print(f"Final Payable Amount: {final_total:.1f}")
item_totals, grand_before, grand_after = calculate_cart_total(cart)

discount_percentage, discount_amount, final_total = apply_bulk_discount(
    grand_after
)

print_bill(
    cart,
    item_totals,
    grand_before,
    grand_after,
    final_total,
    discount_percentage,
    discount_amount
)
print("\nFirst 2 items:")
for item in cart[:2]:
    print(item["name"], end=", ")

print("\nLast 1 item:")
for item in cart[-1:]:
    print(item["name"], end=", ")

print("\nEvery second item:")
for item in cart[::2]:
    print(item["name"], end=", ")

