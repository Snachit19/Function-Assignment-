inventory = [{'name': 'Laptop', 'price': 50000, 'quantity': 5}]

def add_product():
    name = input("Enter product name: ").strip()
    
    for product in inventory:
        if product['name'].lower() == name.lower():
            print("Product already exists!")
            return
    
    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
        if price <= 0 or quantity <= 0:
            print("Price and quantity must be positive numbers!")
            return
    except ValueError:
        print("Invalid input! Price must be a number and quantity must be an integer.")
        return
    
    inventory.append({'name': name, 'price': price, 'quantity': quantity})
    print(f"Product '{name}' added successfully!")

def view_products():
    if not inventory:
        print("Inventory is empty!")
        return
    print(f"{'Name':<15}{'Price':<10}{'Quantity':<10}")
    print("-"*35)
    for product in inventory:
        print(f"{product['name']:<15}{product['price']:<10}{product['quantity']:<10}")

def update_product():
    name = input("Enter the product name to update: ").strip()
    for product in inventory:
        if product['name'].lower() == name.lower():
            try:
                new_price = float(input("Enter new price: "))
                new_quantity = int(input("Enter new quantity: "))
                if new_price <= 0 or new_quantity <= 0:
                    print("Price and quantity must be positive numbers!")
                    return
            except ValueError:
                print("Invalid input! Price must be a number and quantity must be an integer.")
                return
            
            product['price'] = new_price
            product['quantity'] = new_quantity
            print(f"Product '{name}' updated successfully!")
            return
    print("Product not found!")

def delete_product():
    name = input("Enter the product name to delete: ").strip()
    for product in inventory:
        if product['name'].lower() == name.lower():
            inventory.remove(product)
            print(f"Product '{name}' deleted successfully!")
            return
    print("Product not found!")

def total_inventory_value():
    total = sum(product['price'] * product['quantity'] for product in inventory)
    print(f"Total inventory value: {total}")

def main():
    while True:
        print("\n--- Inventory Management ---")
        print("1. Add new product")
        print("2. View all products")
        print("3. Update product details")
        print("4. Delete a product")
        print("5. Calculate total inventory value")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            add_product()
        elif choice == '2':
            view_products()
        elif choice == '3':
            update_product()
        elif choice == '4':
            delete_product()
        elif choice == '5':
            total_inventory_value()
        elif choice == '6':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

main()