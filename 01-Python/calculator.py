print("========== Calculator ==========")

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

print("\nChoose Operation")
print("+")
print("-")
print("*")
print("/")
print("%")

choice = input("Enter Operation: ")

if choice == "+":
    print("Result =", num1 + num2)

elif choice == "-":
    print("Result =", num1 - num2)

elif choice == "*":
    print("Result =", num1 * num2)

elif choice == "/":
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Division by zero is not allowed.")

elif choice == "%":
    if num2 != 0:
        print(f"Result = {num1 % num2}")
    else:
        print("Cannot perform modulus with zero.")

else:
    print("Invalid Operation")

print("\nDo you want to perform another calculation? (Y/N)")
response = input("Enter your choice: ")
if response == "Y" or response == "y":
    print("\nRestarting calculator...")
    exec(open("calculator.py").read())
else:
    print("\nThank you for using the calculator!")  