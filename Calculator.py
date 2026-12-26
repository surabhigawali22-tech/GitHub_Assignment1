# Calculator program - GitHub Assignment
print("===== SIMPLE CALCULATOR =====")
print("\nWelcome to My Calculator Project!\n")

num1 = float(input("Enter first number: ")) 
num2 = float(input("Enter second number: "))

while True:

    print("\nSelect an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero!")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")


print("Thank you for using the calculator!")
