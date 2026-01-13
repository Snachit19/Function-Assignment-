import re

contacts = [
    {'name': 'Ram kc', 'phone': '9801234567', 'email': 'ram@email.com'}
]
def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def is_valid_email(email):
    return '@' in email and '.' in email

def is_duplicate(name):
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            return True
    return False

def add_contact():
    name = input("Enter name: ").strip()
    if is_duplicate(name):
        print("Contact already exists!")
        return
    phone = input("Enter phone number (10 digits): ").strip()
    if not is_valid_phone(phone):
        print("Invalid phone number! Must be 10 digits.")
        return
    email = input("Enter email: ").strip()
    if not is_valid_email(email):
        print("Invalid email! Must contain '@' and '.'")
        return
    contacts.append({'name': name, 'phone': phone, 'email': email})
    print(f"Contact '{name}' added successfully!")

def display_contacts():
    if not contacts:
        print("No contacts to display!")
        return
    print(f"{'Name':<20}{'Phone':<15}{'Email':<25}")
    print("-"*60)
    for contact in contacts:
        print(f"{contact['name']:<20}{contact['phone']:<15}{contact['email']:<25}")

def search_contact():
    name = input("Enter name to search: ").strip()
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            print("Contact found:")
            print(f"Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            return
    print("Contact not found!")

def update_contact():
    name = input("Enter name of contact to update: ").strip()
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            phone = input("Enter new phone number (10 digits): ").strip()
            if not is_valid_phone(phone):
                print("Invalid phone number! Must be 10 digits.")
                return
            email = input("Enter new email: ").strip()
            if not is_valid_email(email):
                print("Invalid email! Must contain '@' and '.'")
                return
            contact['phone'] = phone
            contact['email'] = email
            print(f"Contact '{name}' updated successfully!")
            return
    print("Contact not found!")

def delete_contact():
    name = input("Enter name of contact to delete: ").strip()
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            contacts.remove(contact)
            print(f"Contact '{name}' deleted successfully!")
            return
    print("Contact not found!")

def sort_contacts():
    contacts.sort(key=lambda x: x['name'].lower())
    print("Contacts sorted alphabetically by name.")

def main():
    while True:
        print("\n--- Contact Management System ---")
        print("1. Add contact")
        print("2. Display all contacts")
        print("3. Search contact by name")
        print("4. Update contact information")
        print("5. Delete contact")
        print("6. Sort contacts alphabetically")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            add_contact()
        elif choice == '2':
            display_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            sort_contacts()
        elif choice == '7':
            print("Exiting Contact Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")

main()