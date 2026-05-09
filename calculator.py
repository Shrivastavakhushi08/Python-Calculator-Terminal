# Calculator with Error Handling

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def modulus(a, b):
    return a % b

def power(a, b):
    return a ** b


while True:

    print("\n===== PYTHON CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '7':
        print("Calculator Closed Successfully!")
        break

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print("Result:", add(num1, num2))

        elif choice == '2':
            print("Result:", subtract(num1, num2))

        elif choice == '3':
            print("Result:", multiply(num1, num2))

        elif choice == '4':

            # Error Handling for divide by zero
            if num2 == 0:
                print("Error! Division by zero is not allowed.")
            else:
                print("Result:", divide(num1, num2))

        elif choice == '5':
            print("Result:", modulus(num1, num2))

        elif choice == '6':
            print("Result:", power(num1, num2))

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Error! Please enter valid numbers.")

    except Exception as e:
        print("Unexpected Error:", e)