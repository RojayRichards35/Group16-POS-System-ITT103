# Point of Sales System

# List of Available Products
products = {
    "Eggs": {"price": 350, "stock": 126},
    "Apple Juice": {"price": 250, "stock": 28},
    "Cheese Snack": {"price": 120, "stock": 55},
    "Rice": {"price": 150, "stock": 200},
    "Chicken": {"price": 400, "stock": 67},
    "Salt": {"price": 100, "stock": 50},
    "Bread": {"price": 375, "stock": 100},
    "Milk": {"price": 250, "stock": 75},
    "Fruit Plate": {"price": 350, "stock": 20},
    "Soap": {"price": 125, "stock": 25},
    }

TAX_RATE = 0.10
DISCOUNT_RATE = 0.05

# Display Items
def display_items():
    print("Available Items:")
    for item, details in products.items():
        print(f"{item} - Price: ${details['price']} | Stock: {details['stock']}")


# Add Items to Cart
def add_items_to_cart(cart):
    display_items()
    item = input("Enter the name of the product:")

    if item in products:
        try:
            quantity = int(input("Enter the amount of this item you want:"))
            if quantity <= 0:
                print ("Invalid Amount.")
                return

            if quantity <= products[item]["stock"]:
                if item in cart:
                    cart[item]["quantity"] += quantity
                else:
                    cart[item] = {
                        "price": products[item]["price"],
                        "quantity": quantity
                    }
                products[item]["stock"] -= quantity
                print(f"{item} added to cart.")
            else:
                print("Not enough stock available.")
        except ValueError:
            print("Invalid input.")
    else:
        print("Item not found.")

# Remove Items from Cart
def remove_items_from_cart(cart):
    item = input("Enter the item you want to remove")

    if item in cart:
        products[item]["stock"] += cart[item]["quantity"]
        del cart[item]
        print(f"{item} is removed from your cart")
    else:
        print("Item not found in cart")
        
        

# View Cart
def view_cart(cart):
    if not cart:
        print("The cart is empty")
        return

    print("Shopping Cart:")
    total = 0
    for item, details in cart.items():
        item_total = details["price"] * details["quantity"]
        total += item_total
        print(f"{item} - Qty: {details['quantity']} - Total: ${item_total}")
    print(f"Subtotal: ${total}")


def checkout(cart):
    if not cart:
        print("The cart is empty")
        return

    subtotal = sum(details["price"] * details["quantity"] for details in cart.values())
    tax = subtotal * TAX_RATE
    total = subtotal + tax

    discount = 0
    if subtotal > 5000:
        discount = subtotal * DISCOUNT_RATE
        total -= discount

    print(f"Subtotal: ${subtotal}")
    print(f"Tax (10%): ${tax}")
    print(f"Discount: ${discount}")
    print(f"Total Due: ${total}")

    # 
    while True:
        try:
            payment = float(input("Enter the payment amount: "))
            if payment < total:
                print("Insufficient Payment Amount")
            else:
                change = payment - total
                print_receipt(cart, subtotal, tax, discount, total, payment, change)
                cart.clear()
                break
        except ValueError:
            print("Invalid input.")


# Receipt
def print_receipt(cart, subtotal, tax, discount, total, payment, change):
    print("===== Best Buy Retail Store =====")
    print("---------- RECEIPT ----------")

    for item, details in cart.items():
        item_total = details["price"] * details["quantity"]
        print(f"{item} x{details['quantity']} @ ${details['price']} = ${item_total}")

    print("--------------------------------")
    print(f"Subtotal: ${subtotal}")
    print(f"Tax: ${tax}")
    print(f"Discount: ${discount}")
    print(f"Total: ${total}")
    print(f"Paid: ${payment}")
    print(f"Change: ${change}")
    print("Thank you for shopping with Best Buy Retail Store!")
    print("--------------------------------")  


# Low Stock Alert
def low_stock_alert():
    print("Low Stock Alerts:")
    for item, details in products.items():
        if details["stock"] < 5:
            print(f"{item} is low on stock (Remaining: {details['stock']})")


# Main Program
def main():
    while True:
        cart = {}

        while True:
            print("--- POS MENU ---")
            print("1. Add Item")
            print("2. Remove Item")
            print("3. View Cart")
            print("4. Checkout")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                add_items_to_cart(cart)
                low_stock_alert()
            elif choice == "2":
                remove_items_from_cart(cart)
            elif choice == "3":
                view_cart(cart)
            elif choice == "4":
                checkout(cart)
                break
            elif choice == "5":
                print("Exiting system...")
                return
            else:
                print("Invalid choice.")


# Run Program
main()   
    
                
            
            
        

        
    
    
