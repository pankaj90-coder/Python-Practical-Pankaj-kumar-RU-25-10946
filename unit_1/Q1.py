
import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def armstrong(n):
    digits = str(abs(n))
    return sum(int(x) ** len(digits) for x in digits) == n

def palindrome(n):
    return str(n) == str(n)[::-1]

while True:
    print("\n1. Prime Check and Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("0. Exit")

    choice = input("Enter choice: ")

    if not choice.isdigit():
        print("Invalid input")
        continue

    choice = int(choice)

    if choice == 0:
        break

    elif choice == 1:
        n = int(input("Enter number: "))
        print("Prime:", is_prime(n))
        print("Prime Factors:", prime_factors(n) if n > 1 else [])

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Armstrong:", armstrong(n))
        print("Palindrome:", palindrome(n))

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    else:
        print("Invalid choice")