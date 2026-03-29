contacts = {}
def add_contact(name: str, phone: int):
    contacts[name] = phone
def get_contact(name: str):
    return contacts.get(name, "Contact not found")
def delete_contact(name: str):
    if name in contacts:
        del contacts[name]
        return "Contact deleted"
    else:
        return "Contact not found"
def list_contacts():
    return contacts
if __name__ == "__main__":
    print("Welcome to the Contact Manager!")
    while True:
        print("\nOptions:")
        print("1. Add Contact")
        print("2. Get Contact")
        print("3. Delete Contact")
        print("4. List Contacts")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            name = input("Enter contact name: ")
            phone = int(input("Enter contact phone number: "))
            add_contact(name, phone)
            print("Contact added successfully!")
        elif choice == '2':
            name = input("Enter contact name: ")
            print(get_contact(name))
        elif choice == '3':
            name = input("Enter contact name: ")
            print(delete_contact(name))
        elif choice == '4':
            print(list_contacts())
        elif choice == '5':
            print("Exiting Contact Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")