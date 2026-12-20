

import math

class NegativeSqrtError(Exception):
    pass


history = []

def calculator():

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")

    choice = input("Enter choice: ")

    try:

        if choice in ["1", "2", "3", "4", "5"]:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b

            elif choice == "2":
                result = a - b

            elif choice == "3":
                result = a * b

            elif choice == "4":
                result = a / b

            else:
                result = a ** b

        elif choice == "6":

            a = float(input("Enter number: "))

            if a < 0:
                raise NegativeSqrtError("Negative square root")

            result = math.sqrt(a)

        elif choice == "7":

            a = float(input("Enter number: "))
            result = math.log(a)

        elif choice == "8":

            a = float(input("Enter angle: "))
            result = math.sin(math.radians(a))

        elif choice == "9":

            a = float(input("Enter angle: "))
            result = math.cos(math.radians(a))

        else:
            print("Invalid choice")
            return

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except OverflowError:
        print("Overflow Error")

    except NegativeSqrtError as e:
        print(e)

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Calculation completed")


while True:

    calculator()

    again = input("\nContinue? (y/n): ")

    if again.lower() != "y":
        break

print("\nCalculation History:", history)