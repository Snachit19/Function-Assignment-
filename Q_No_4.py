def add(a,b):
    return a+b
def substraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    if b == 0:
        return "Invalid"
    else:
        return a/b
while True:
    choice = input("Enter Add, Subtract, Multiply, Divide, Exit:")
    if choice.lower() == "add":
        x = add(int(input('Enter first number:')),int(input('Enter ssecond number:')))
        print(x)
    elif choice.lower() == "subtract":
        x = substraction(int(input('Enter first number:')),int(input('Enter ssecond number:')))
        print(x)
    elif choice.lower() == "multiply":
        x = multiplication(int(input('Enter first number:')),int(input('Enter ssecond number:')))
        print(x)
    elif choice.lower() == "divide":
        x = division(int(input('Enter first number:')),int(input('Enter ssecond number:')))
        print(x)
    elif choice.lower() == 'exit':
        print("Thank you")
        break