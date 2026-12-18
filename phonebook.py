# Simple Phonebook - a beginner-friendly Python project
# Contacts are saved in a text file so they are not lost when you close the program.

FILE_NAME = "contacts.txt"


def load_contacts():
    contacts = {}
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                name, phone = line.strip().split(",")
                contacts[name] = phone
    except FileNotFoundError:
        pass  # no file yet, start with an empty phonebook
    return contacts


def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for name, phone in contacts.items():
            file.write(name + "," + phone + "\n")


contacts = load_contacts()

while True:
    print("\n--- Phonebook ---")
    print("1. Add contact")
    print("2. Show all contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")
    choice = input("Choose a number: ")

    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone: ").strip()
        if name == "" or phone == "":
            print("Name and phone cannot be empty.")
        else:
            contacts[name] = phone
            save_contacts(contacts)
            print("Contact saved.")

    elif choice == "2":
        if len(contacts) == 0:
            print("Phonebook is empty.")
        for name, phone in contacts.items():
            print(name, "-", phone)

    elif choice == "3":
        search = input("Search name: ").strip().lower()
        found = False
        for name, phone in contacts.items():
            if search in name.lower():
                print(name, "-", phone)
                found = True
        if not found:
            print("Contact not found.")

    elif choice == "4":
        name = input("Name to delete: ").strip()
        if name in contacts:
            del contacts[name]
            save_contacts(contacts)
            print("Contact deleted.")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Wrong choice, try again.")
