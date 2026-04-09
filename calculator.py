def add(num1, num2):
    return num1 + num2

def substract(num1, num2):
    return num1 - num2

def multiplication(num1, num2):
    return num1 * num2

def division(num1, num2):
    return num1 / num2

print("Please select the operation.")
print("a. Add")
print("b. Substract")
print("c. Multiplication")
print("d. Division")

choice = input("Please enter choice a, b, c or d: ")

num_1 = int(input("Please enter the first number: "))
num_2 = int(input("Please enter the secound number: "))

if choice == "a":
    print (num_1, " + ", num_2, " = ", add(num_1, num_2))
    
elif choice == "b":
    print (num_1, " - ", num_2, " = ", substract(num_1, num_2))
    
elif choice == "c":
    print (num_1, " * ", num_2, " = ", multiplication(num_1, num_2))
    
elif choice == "d":
    print (num_1, " / ", num_2, " = ", division(num_1, num_2))