# coffee_app.py

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    def __init__(self):
        self.items = []
        self.total = 0

    def add_coffee(self, coffee):
        self.items.append(coffee)
        self.total += coffee.price
        print(f"Added {coffee.name} — ₹{coffee.price}")

    def show_order(self):
        if not self.items:
            print("No items ordered yet.")
        else:
            print("\nYour Order:")
            for i, c in enumerate(self.items, start=1):
                print(f"{i}. {c.name} — ₹{c.price}")
            print(f"Total = ₹{self.total}")

def show_menu(menu):
    print("\nCoffee Menu:")
    for key, coffee in menu.items():
        print(f"{key}. {coffee.name} — ₹{coffee.price}")

def main():
    # Menu setup
    menu = {
        "1": Coffee("Espresso", 80),
        "2": Coffee("Latte", 120),
        "3": Coffee("Cappuccino", 110),
        "4": Coffee("Black Coffee", 70),
        "5": Coffee("Exit", 0)
    }

    order = Order()

    while True:
        show_menu(menu)
        choice = input("Choose your coffee (1–5): ")

        if choice == "5":
            print("\nCheckout:")
            order.show_order()
            print("Thanks for visiting! ☕")
            break

        if choice in menu and choice != "5":
            order.add_coffee(menu[choice])
        else:
            print("Invalid choice — please enter a valid option.")

if __name__ == "__main__":
    main()
