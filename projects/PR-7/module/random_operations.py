import random
import string

def generate_random_number():
    start = int(input("Enter the start range: "))  
    end = int(input("Enter the end range: "))
    print("Random Number = ", random.randint(start, end))

def generate_random_string():
    length = int(input("Enter string length: "))
    characters = string.ascii_letters
    result = ""
    for i in range(length):
        result += random.choice(characters)
    print("Random String = ", result)

def create_random_password():
    length = int(input("Enter password length: "))
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for i in range(length):
        password += random.choice(characters)
    print("Random Password = ", password)

def generate_otp():
    otp = ""
    for i in range(6):
        otp += str(random.randint(0, 9))
    print("Generated OTP = ", otp)

def random_menu():
    while True:
        print("\n---------- Random Operations ----------")
        print("1. Generate Random Number")
        print("2. Generate Random String")
        print("3. Create Random Password")
        print("4. Generate OTP")
        print("5. Back to main menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            print()
            generate_random_number()
        elif choice == '2':
            print()
            generate_random_string()
        elif choice == '3':
            print()
            create_random_password()
        elif choice == '4':
            print()
            generate_otp()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")