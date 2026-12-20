

operations = 0

def fibonacci(n):
    global operations
    operations += 1

    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)


def factorial(n):
    global operations
    operations += 1

    if n <= 1:
        return 1

    return n * factorial(n-1)


def recursive_sum(lst):
    global operations
    operations += 1

    if not lst:
        return 0

    return lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    global operations
    operations += 1

    if high is None:
        high = len(lst) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if lst[mid] == target:
        return mid

    elif target < lst[mid]:
        return binary_search(lst, target, low, mid-1)

    else:
        return binary_search(lst, target, mid+1, high)


def greet(name="Student", message="Welcome"):
    return message + " " + name


def scope_demo():
    local = "Local Variable"
    return local


while True:

    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive Sum")
    print("4. Binary Search")
    print("5. Data Pipeline")
    print("6. Arguments and Scope")
    print("0. Exit")

    choice = input("Enter choice: ")

    try:

        if choice == "0":
            break

        elif choice == "1":
            n = int(input("Enter number: "))
            print([fibonacci(i) for i in range(n)])

        elif choice == "2":
            n = int(input("Enter number: "))
            if n < 0:
                raise ValueError("Negative number not allowed")
            print("Factorial:", factorial(n))

        elif choice == "3":
            nums = list(map(int, input("Enter numbers: ").split()))
            print("Sum:", recursive_sum(nums))

        elif choice == "4":
            nums = sorted(map(int, input("Enter numbers: ").split()))
            target = int(input("Enter target: "))
            print("Index:", binary_search(nums, target))

        elif choice == "5":
            nums = list(map(int, input("Enter numbers: ").split()))

            clean = list(filter(lambda x: x >= 0, nums))
            even = list(filter(lambda x: x % 2 == 0, clean))
            squared = list(map(lambda x: x ** 2, even))
            discounted = list(map(lambda x: x * 0.9, even))

            print("Cleaned:", clean)
            print("Even:", even)
            print("Squared:", squared)
            print("Discounted:", discounted)

        elif choice == "6":
            name = input("Enter name: ")
            print(greet(name=name, message="Hello"))
            print(scope_demo())
            print("Operations:", operations)

        else:
            print("Invalid choice")

    except (ValueError, RecursionError) as e:
        print("Error:", e)