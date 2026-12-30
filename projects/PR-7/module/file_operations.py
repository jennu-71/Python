def create_file():
    filename = input("Enter the filename: ")
    file = open(filename, "w")
    file.close()
    print("File created successfully!")

def write_file():
    filename = input("Enter the filename: ")
    data = input("Enter content: ")
    file = open(filename, "w")
    file.write(data)
    file.close()
    print("Data written to file successfully!")

def read_file():
    filename = input("Enter the filename: ")
    try:
        file = open(filename, "r")
        content = file.read()
        print("File Content:\n", content)
        file.close()
    except FileNotFoundError:
        print("File not found. Please check the filename.")

def append_file():
    filename = input("Enter the filename: ")
    data = input("Enter content to append: ")
    file = open(filename, "a")
    file.write(data)
    file.close()
    print("Data appended to file successfully!")

def file_menu():
    while True:
        print("\n----------- File Operations Menu -----------")
        print("1. Create a new file")
        print("2. Write to a File")
        print("3. Read from a File")
        print("4. Append to a File")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print()
            create_file()
        elif choice == "2":
            print()
            write_file()
        elif choice == "3":
            print()
            read_file()
        elif choice == "4":
            print()
            append_file()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")