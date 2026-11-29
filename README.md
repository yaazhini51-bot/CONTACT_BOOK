# Contact Book Using Python

## Project Description
The Contact Book is a menu-driven Python application that helps users store and manage contact information.

It allows users to add, view, search, edit and delete contacts. Contact details are stored in a JSON file so that the data remains available even after restarting the program.

## Features
- Add new contacts.
- List all saved contacts.
- Search contacts using part of a name.
- Edit existing contact details.
- Delete contacts.
- Store contact information in a JSON file.
- Handle missing or corrupted JSON files by starting with an empty contact list.
- Save changes automatically.

## Technologies Used
- Python
- JSON Module
- Dictionary
- List
- Functions
- File Handling

## Project Files
- `contact_book.py` – Main Python application.
- `README.md` – Project documentation.
- `contacts.json` – Stores contact information automatically.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python contact_book.py
```

4. Select an option from the menu.
5. Enter the contact details.
6. Manage your contacts using the available options.

## Menu Options

1. Add Contact
2. List Contacts
3. Search Contact
4. Edit Contact
5. Delete Contact
6. Exit

## Example Output

```text
===== CONTACT BOOK =====
1. Add Contact
2. List Contacts
3. Search Contact
4. Edit Contact
5. Delete Contact
6. Exit

Enter your choice: 1

Enter name: John
Enter phone number: 9876543210
Enter email: john@gmail.com

Contact added successfully!
```

## JSON Storage Example

```json
[
    {
        "name": "John",
        "phone": "9876543210",
        "email": "john@gmail.com"
    }
]
```

## Conclusion
This project demonstrates how to create a menu-driven contact management system using Python. It uses JSON file handling to store contact information permanently and provides basic operations to manage contacts efficiently.
