import math
from turtle import width

def calculate_factorial():
    num = int(input("Enter a number: "))
    facto = 1
    for i in range(1, num + 1):
        facto = facto * i
    print("Factorial: ", facto)

def compound_interest():
    principal = int(input("Enter the principal amount: "))
    rate = int(input("Enter the rate of interest in %: "))
    time = int(input("Enter the time in years: "))
    amount = principal * (1 + rate / 100) ** time
    print("Compound Interest: ", round(amount - principal, 2))

def trignometric_calculations():
    angle = float(input("Enter the angle in degrees: "))
    radians = math.radians(angle)
    sine = math.sin(radians)
    cosine = math.cos(radians)
    tangent = math.tan(radians)
    print(f"Sine: {sine}, Cosine: {cosine}, Tangent: {tangent}")

def area_of_geometric_shapes():
    while True:
        print("\n1. Circle")
        print("2. Rectangle")
        print("3. Triangle")
        print("4. Square") 
        print("5. Back to main menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            radius = float(input("Enter the radius of the circle: "))
            area = math.pi * radius ** 2
            print("Area of Circle = ", round(area, 2))

        elif choice == '2':
            length = float(input("Enter the length of the rectangle: "))
            width = float(input("Enter the width of the rectangle: "))
            area = length * width
            print("Area of Rectangle = ", round(area, 2))

        elif choice == '3':
            base = float(input("Enter the base of the triangle: "))
            height = float(input("Enter the height of the triangle: "))
            area = 0.5 * base * height
            print("Area of Triangle = ", round(area, 2))

        elif choice == '4':
            side = float(input("Enter the side of the square: "))
            area = side ** 2
            print("Area of Square = ", round(area, 2))

        elif choice == '5':
            break

        else:
            print("Invalid choice. Please try again.")

def mathematical_operations_menu():
    while True:
        print("\n---------- Mathematical Operations Menu ----------")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            print()
            calculate_factorial()
        elif choice == '2':
            print()
            compound_interest()
        elif choice == '3':
            print()
            trignometric_calculations()
        elif choice == '4':
            print()
            area_of_geometric_shapes()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")