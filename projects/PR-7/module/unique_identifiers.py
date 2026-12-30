import uuid

def unique_id_menu():
    while True:
        print("\n---------- Generate Unique Identifiers ----------")
        print("1. Generate Unique Identifier")
        print("2. Back to main menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            print()
            unique_id = uuid.uuid4()
            print("Generated Unique Identifier = ", unique_id)
        elif choice == '2':
            break
        else:
            print("Invalid choice. Please try again.")
