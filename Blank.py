print("Hello Aria , " + "This is the Calculator Code")

print("So Hansen What would you like me to calculate today?")

print(" I can just show the calulate code here ARIA")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("choose operation (+, -, *, /): ")

if operation == "+":
    print(num1 + num2)

elif operation == "-":
    print(num1 - num2)

elif operation == "*":
    print(num1 * num2)

elif operation == "/":
    if num2 == 0:
        print("Error: cant divide by zero")
    else:
        print(num1 / num2)
else:
    print("Invalid operation. Choose +, -, *, or /")

   