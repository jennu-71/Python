import datetime
import time

def display_current_datetime():
    print("Current Date and Time:", datetime.datetime.now())

def date_time_difference():
    date1 = input("Enter first date (YYYY-MM-DD): ")
    date2 = input("Enter second date (YYYY-MM-DD): ")
    
    d1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(date2, "%Y-%m-%d")

    print("Difference between dates:", abs(d2 - d1))

def custom_date_format():
    now = datetime.datetime.now()
    print("1. ", now.strftime("%d-%m-%Y"))
    print("2. ", now.strftime("%B %d, %Y"))
    print("3. ", now.strftime("%A, %d %B %Y"))

def stopwatch():
    input("Press Enter to start the stopwatch...")
    start_time = time.time()
    input("Press Enter to stop the stopwatch...")
    end_time = time.time()

    print("Taken Time: ", round(end_time - start_time, 2), "seconds")

def countdown_timer():
    seconds = int(input("Enter countdown time in seconds: "))
    while seconds:
        mins, secs = divmod(seconds, 60)
        timer = '{:02d}:{:02d}'.format(mins, secs)
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1
    print("Time's up!")

def datetime_menu():
    while True:
        print("\n----------- DateTime and Time Operations Menu -----------")
        print("1. Display Current Date and Time")
        print("2. Calculate Difference Between Two Dates/Times")
        print("3. Format Date and Time in Custom Formats")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print()
            display_current_datetime()
        elif choice == "2":
            print()
            date_time_difference()
        elif choice == "3":
            print()
            custom_date_format()
        elif choice == "4":
            print()
            stopwatch()
        elif choice == "5":
            print()
            countdown_timer()
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please try again.")