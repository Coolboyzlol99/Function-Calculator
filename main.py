#Starting print
print("In this program I have built a calculator.")

#Defining function
def add(num1, num2):
    return(num1 + num2)
def subtract(num1, num2):
    return(num1 - num2)
def multiply(num1, num2):
    return(num1 * num2)
def divide(num1, num2):
    try:
        return(num1 / num2)
    except ZeroDivisionError:
        print("You cannot divide by zero.")

#Number input
try:
    num1 = float(input("Enter 1st number: "))
    num2 = float(input("Enter 2nd number: "))

    print("No. 1: Addition")
    print("No. 2: Subtraction")
    print("No. 3: Multiplication")
    print("No. 4: Division")
    choice = int(input("Enter your choice as 1, 2, 3, 4: "))
    if choice == 1:
        print(num1 ,"+", num2 ,"is", add(num1, num2))
    elif choice == 2:
        print(num1 ,"-", num2 ,"is", subtract(num1, num2))
    elif choice == 3:
        print(num1 ,"*", num2 ,"is", multiply(num1, num2))
    elif choice == 4:
        print(num1 ,"/", num2 ,"is", divide(num1, num2))
    else:
        print("Please enter a valid choice!")
except ValueError:
    print("Please enter a valid number!")
finally:
    print("Thank you!")