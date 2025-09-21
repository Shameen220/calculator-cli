def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

print("Simple Calculator (CLI)")
print("Operations: +  -  *  /")
print("Type 'exit' to quit\n")

while True:
    choice = input("Enter operation (+, -, *, /) or 'exit': ").strip()

    if choice == 'exit':
        print("Exiting calculator. Goodbye!")
        break

    if choice not in ('+', '-', '*', '/'):
        print("Invalid operation. Try again.\n")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.\n")
        continue

    if choice == '+':
        print("Result:", add(num1, num2))
    elif choice == '-':
        print("Result:", subtract(num1, num2))
    elif choice == '*':
        print("Result:", multiply(num1, num2))
    elif choice == '/':
        print("Result:", divide(num1, num2))

    print()