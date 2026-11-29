
import json
from pathlib import Path

FILE_NAME = Path(__file__).with_name("contacts.json")

def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

            if isinstance(contacts, list):
                return contacts

            return []

    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("Name and phone number are required!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


def list_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n===== CONTACT LIST =====")

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


def search_contact(contacts):
    search_name = input("Enter name to search: ").strip().lower()

    if not search_name:
        print("Please enter a name to search.")
        return

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("\nContact found:")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("No matching contact found.")


def edit_contact(contacts):
    list_contacts(contacts)

    if not contacts:
        return

    try:
        number = int(input("Enter contact number to edit: "))

        if number < 1 or number > len(contacts):
            print("Invalid contact number!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    contact = contacts[number - 1]

    print("Press Enter to keep the existing value.")

    name = input(f"New name ({contact['name']}): ").strip()
    phone = input(f"New phone ({contact['phone']}): ").strip()
    email = input(f"New email ({contact['email']}): ").strip()

    if name:
        contact["name"] = name

    if phone:
        contact["phone"] = phone

    if email:
        contact["email"] = email

    save_contacts(contacts)
    print("Contact updated successfully!")


def delete_contact(contacts):
    list_contacts(contacts)

    if not contacts:
        return

    try:
        number = int(input("Enter contact number to delete: "))

        if number < 1 or number > len(contacts):
            print("Invalid contact number!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    removed = contacts.pop(number - 1)
    save_contacts(contacts)

    print(removed["name"], "deleted successfully!")


def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            edit_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
