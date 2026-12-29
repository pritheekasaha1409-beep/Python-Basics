print("-----------MENU-----------\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Factorial")

def get_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Invalid number!")
        return None

def calculate(choice):
    if choice in (1, 2, 3, 4):
        n1 = get_number("Enter first number: ")
        n2 = get_number("Enter second number: ")
        if n1 is None or n2 is None:
            return

        if choice == 1:
            print("Addition of", n1, "and", n2, "is", n1 + n2)
        elif choice == 2:
            print("Subtraction of", n1, "and", n2, "is", n1 - n2)
        elif choice == 3:
            print("Multiplication of", n1, "and", n2, "is", n1 * n2)
        elif n2 == 0:
            print("Not possible! Division by zero!")
        else:
            print("Division of", n1, "and", n2, "is", n1 / n2)
    elif choice == 5:
        try:
            n = int(input("Enter a number: "))
        except ValueError:
            print("Invalid number!")
            return
        if n < 0:
            print("Factorial is not defined for negative numbers!")
            return
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        print("Factorial of", n, "is", fact)
    else:
        print("Invalid Choice!")

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Factorial 0.Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid Choice!")
        continue
    if choice == 0:
        break
    calculate(choice)