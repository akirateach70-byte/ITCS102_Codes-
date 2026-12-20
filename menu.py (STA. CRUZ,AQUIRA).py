#ITCS101 FINAL PROJECT
#FUNDAMENTAL OF PYTHON PROGRAMMING (BASIC MENU)

print("Welcome to Python Programming Learning Menu!")
name = input("May I know your name? ")
print(f"Hey there, {name}! Are you ready to explore the basics of Python? No? You don't get a choice anyway :>")

proceed_program = input("Would you like to continue? (Put True if Yes and if No type False): ")

if proceed_program.strip().lower() == "false":
    print("Thank you for visiting our Python Learning Menu!")
    print("Have a great day. Goodbye!")
    exit()


#1. PRINT STATEMENTS
def print_examples():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("1. Basic Print Statement")
        print("2. Using Multiple Print Statements")
        print("3. Displaying Variables")
        print("0. Back to Main Menu")

        choice = input("Choose a number: ").strip()

        if choice == "1":
            print('>> "Hello, World!" is often the first message displayed when learning Python.')

        elif choice == "2":
            print(">> Welcome to the world of Python programming!")
            print(">> Let's discover how simple coding can be.")

        elif choice == "3":
            name = "Student"
            print(">> Greetings! Welcome to programming,", name)

        elif choice == "0":
            return

        else:
            print(">> Sorry, that option is not available. Please choose from 1-3 or 0.")


#2. VARIABLES
def variable_examples():
    while True:
        print("\n VARIABLES :")
        print("1. String Variable")
        print("2. Integer Variable")
        print("3. Working with Multiple Variables")
        print("0. Back to Main Menu")

        choice = input("Select a number: ").strip()

        if choice == "1":
            name = "Aki"
            print(f'>> The name "{name}" is stored as a string. A string is simply a type of data that contains text or characters.')

        elif choice == "2":
            age = 18
            print(f'>> The age "{age}" is stored as an integer. It is a whole number without a decimal point.')

        elif choice == "3":
            name = "Kiki"
            age = 18
            course = "BSIT"

            print(f'>> Name: "{name}" - String Variable')
            print(f'>> Age: "{age}" - Integer Variable')
            print(f'>> Course: "{course}" - String Variable')

        elif choice == "0":
            return

        else:
            print(">> Invalid selection. Kindly choose an option from 1-3 or 0.")


#3. OPERATORS
def operator_examples():
    while True:
        print("\n OPERATORS :")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Comparison")
        print("0. Back to Main Menu")

        choice = input("Choose a number: ").strip()

        if choice == "0":
            return

        elif choice in ("1", "2", "3", "4", "5"):
            try:
                num1 = float(input("Enter the first value: "))
                num2 = float(input("Enter the second value: "))

                if choice == "1":
                    print(">> Addition combines two values to get their total.")
                    print(">> Answer:", num1 + num2)

                elif choice == "2":
                    print(">> Subtraction finds the difference between two values.")
                    print(">> Answer:", num1 - num2)

                elif choice == "3":
                    print(">> Multiplication finds the product of two values.")
                    print(">> Answer:", num1 * num2)

                elif choice == "4":
                    if num2 == 0:
                        print(">> Division by zero is not allowed.")
                    else:
                        print(">> Division finds the quotient of two values.")
                        print(">> Answer:", num1 / num2)

                elif choice == "5":
                    print(">> Let's see how the two values compare.")
                    print(">> Is the first number greater?", num1 > num2)
                    print(">> Are both numbers equal?", num1 == num2)

            except ValueError:
                print(">> Invalid input. Please enter numerical values.")

        else:
            print(">> Unknown operation for operator . Please select from 1-5 or 0.")


#4. CONDITIONAL STATEMENTS
def conditional_examples():
    while True:
        print("\n CONDITIONAL STATEMENTS :")
        print("1. Positive or Negative")
        print("2. Even or Odd")
        print("3. Grade Evaluation")
        print("0. Back to Main Menu")

        choice = input("Choose a number: ").strip()

        if choice == "1":
            try:
                number = float(input("Enter a value to check: "))

                if number > 0:
                    print(">> The given value is positive.")

                elif number < 0:
                    print(">> The given value is negative.")

                else:
                    print(">> The value is zero, which is neither positive nor negative.")

            except ValueError:
                print(">> Invalid entry. Please provide a valid number.")

        elif choice == "2":
            try:
                number = int(input("Enter a whole number: "))

                if number % 2 == 0:
                    print(">> The given number is EVEN.")
                else:
                    print(">> The given number is ODD.")

            except ValueError:
                print(">> Do please enter a valid whole number.")

        elif choice == "3":
            try:
                grade = float(input("Enter your grade here: "))

                if grade > 95:
                    print(">> Outstanding performance!")

                elif grade >= 90:
                    print(">> Excellent work!")

                elif grade >= 85:
                    print(">> Very good performance!")

                elif grade >= 80:
                    print(">> Good job!")

                elif grade >= 75:
                    print(">> Congratulations! You passed.")

                elif grade >= 0:
                    print(">> Unfortunately, you did not pass.")

                else:
                    print(">> The grade entered is not valid.")

            except ValueError:
                print(">> Invalid grade. Please enter a numerical value.")

        elif choice == "0":
            return

        else:
            print(">> Invalid option. Please select from 1-3 or 0.")


#5th FOR LOOP/S
def loop_examples():
    while True:
        print("\n LOOPING STATEMENTS :")
        print("1. Using For Loop")
        print("2. Using While Loop")
        print("3. Generate a Multiplication Table")
        print("0. Back to the Main Menu")

        choice = input("Please select a number: ")

        if choice == "1":
            for x in range(6):
                print(x)

        elif choice == "2":
            number = 1
            while number <= 5:
                print(number)
                number += 1

        elif choice == "3":
            try:
                number = int(input("Enter a number to multiply: "))
                for x in range(1, 11):
                    print(number, "x", x, "=", number * x)

            except ValueError:
                print(">> Invalid input. Please enter a valid whole number.")

        elif choice == "0":
            break

        else:
            print(">> Invalid option. Please choose a number from 1 to 3 or 0 to return.")


# 6. LISTS
def list_examples():
    gems = ["Quartz", "Pearl", "Amethyst", "Garnet", "Ruby", "Sapphire", "Peridot", "Lapis", "Bismuth", "Nephrite"]

    while True:
        print("\n LISTS :")
        print("1. View All List Items")
        print("2. Insert a New Item")
        print("3. Delete an Item")
        print("4. Find an Item Through Its Index")
        print("0. Back to Main Menu")

        choice = input("What would you like to do? (Chooose a number) ").strip()

        if choice == "1":
            print(">> Here are the gems in your list:", gems)

        elif choice == "2":
            item = input("What gem would you like to include? ")
            gems.append(item)
            print(">> The gem has been added!")
            print(">> Current List:", gems)

        elif choice == "3":
            print(">> Available gems:", gems)
            item = input("Which gem would you like to delete? ")

            if item in gems:
                gems.remove(item)
                print(">> The selected gem has been removed.")
                print(">> Current List:", gems)
            else:
                print(">> The gem you entered does not exist in the list.")

        elif choice == "4":
            print(">> Current List:", gems)

            try:
                index = int(input("Enter the index number (0-9): "))
                print(">> Gem found:", gems[index])

            except (ValueError, IndexError):
                print(">> Invalid index. Please check your input.")

        elif choice == "0":
            return

        else:
            print(">> Please choose a valid option from 1-4 or 0.")


#7. FUNCTIONS
def greet(name):
    print(">> Hello there,", name + "!")
    print(">> Welcome! We hope you enjoy learning Python programming.")


def add_numbers(a, b):
    return a + b


def function_examples():
    while True:
        print("\n FUNCTIONS :")
        print("1. Personalized Greeting")
        print("2. Adding Numbers Through a Function")
        print("0. Back to Main Menu")

        choice = input("Choose a number: ").strip()

        if choice == "1":
            name = input("What name should we use? ")
            greet(name)

        elif choice == "2":
            try:
                num1 = float(input("Enter the first value: "))
                num2 = float(input("Enter the second value: "))

                result = add_numbers(num1, num2)
                print(">> The total sum is:", result)

            except ValueError:
                print(">> Invalid input. Please enter two valid numbers.")

        elif choice == "0":
            return

        else:
            print(">> Invalid selection. Please choose 1, 2, or 0.")


#8. USER-DEFINED PROGRAM
def user_program():
    print("\n CREATE AND RUN YOUR OWN PROGRAM :")
    print("You can now enter your own Python statements.")
    print("When you are finished, type END to run your code.")

    print("\nSample Code:")
    print("name = input('What is your name? ')")
    print("print('Welcome', name)")

    code_lines = []

    while True:
        line = input(">>> ")

        if line.strip().upper() == "END":
            break

        code_lines.append(line)

    code = "\n".join(code_lines)

    if not code.strip():
        print("You haven't entered any code yet.")
        return

    try:
        exec(code)
        print("Your program has finished running!")

    except Exception as error:
        print("An error occurred while running your code:", error)


#MAIN MENU
def main_menu():

    menu_options = {
        "1": print_examples,
        "2": variable_examples,
        "3": operator_examples,
        "4": conditional_examples,
        "5": loop_examples,
        "6": list_examples,
        "7": function_examples,
        "8": user_program
    }
    
    while True:
        print("\n==========================================")
        print("       PYTHON PROGRAMMING MENU")
        print("==========================================")
        print("       [1] Print Statements")
        print("       [2] Variables")
        print("       [3] Operators")
        print("       [4] Conditionals")
        print("       [5] Loops")
        print("       [6] Lists")
        print("       [7] Functions")
        print("       [8] Run Your Own Program")
        print("------------------------------------------")
        print("       [0] Exit")
        print("==========================================")

        choice = input("Enter your chosen topic (0-8): ").strip()

        if choice == "0":
            print("\nThank you for exploring the Fundamentals of Python!")
            print("We appreciate your time. See you again!")
            break

        elif choice in menu_options:
            menu_options[choice]()

        else:
            print(">> Sorry, that's not a valid topic. Please choose a number from 0-8.")


#STARTING THE PROGRAM
if __name__ == "__main__":
    main_menu()
