from module.datetime_operations import datetime_menu
from module.mathematical_operations import mathematical_operations_menu
from module.random_operations import random_menu
from module.unique_identifiers import unique_id_menu
from module.file_operations import file_menu
from module.explore_attributes import explore_attributes

#---------------------------------------------------------------------------
print("\nWelcome to Multi-Utility Toolkit ")

def main():
    while True:
        print("\n" + "=" * 40)
        print("Choose an option:")
        print("1.DateTime and Time operations")
        print("2.Mathematical Operations")
        print("3.Random Data Generation")
        print("4.Generate Unique Identifiers")
        print("5.File Operations")
        print("6.Explore Module Attributes")
        print("7.Exit")
        print("=" * 30)

        choice = input("Enter your choice: ")

#------------------------------------------------------------------------------

        if choice == "1":
            datetime_menu()      


        elif choice == "2":
            mathematical_operations_menu()


        elif choice == "3":
            random_menu()


        elif choice == "4":
            unique_id_menu()


        elif choice == "5":
            file_menu()


        elif choice == "6":
            explore_attributes()


        elif choice == "7":
            print("\n" + "=" * 40)
            print("Thank you for using the Multi-Utility Toolkit Program!")
            break


        else:
            print("Invalid choice. Please try again.")
            

if __name__ == "__main__":
    main()