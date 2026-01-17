# A calculator that:
# Takes two numbers from the user
# Asks the user to choose an operation
# Performs the operation
# Shows the result

# Take input from user 
num1 = float(input("Enter a number : "))
num2 = float(input("Enter second number : "))


print("Choose Operator: +, -, *, /, %")
# ask user from operations
opr = input("Operator : ")

# condition 
if opr == "+":
    print(f"Result : {num1 + num2}")
elif opr == "-":
    print(f"Result : {num1 - num2}")
elif opr == "*":
    print(f"Result : {num1 * num2} ")
elif opr == "/":
    if num2 != 0:
        print(f"Result : {num1 / num2}")
    else:
        print("Error! Division by zero not allowed")
elif opr == "%":
    print (f"Result: {num1 % num2}")
else:
    print("Invalid Operator!")



    