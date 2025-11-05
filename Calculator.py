def add(a,b):
    return a + b

def sub(a,b):
    return a - b

def mult(a,b):
    return a * b

def div(a,b):
    if b == 0:
        return "In Maths any number divided by zero is undefined, Please in put another number\n"
    else :
        return a / b

def sqr(a):
    return a ** 2

def modu(a,b):
    if b == 0:
        return "In Maths any number divided by zero is undefined, Please in put another number\n"
    else :
        return a % b

def sqrt(a):
    if a < 0:
        return "Square root of negative Numbers can't be calculated! Please input Positive number"
    else :
        return a ** 0.5

while True:

    print("\n","=" * 40)
    print()
    print("Welcome To The Calculator Program\n")
    print("Choose The Operation You want to perform\n"
        "1. Addition\n"
        "2. Substraction\n"
        "3. Multiply\n"
        "4. Division\n"
        "5. Squared\n"
        "6. Modulo\n"
        "7. Squared Root\n"
        "8. Exit Program\n")

    operation = input("Which Operation (1-8) do you want to perform: ").strip()

    print()

    if operation == "8":
        print("Thank You For Using This Program!")
        print("\n","=" * 40)

        break

    try:

        if operation not in ("1","2","3","4","5","6","7"):
            print("Invalid Choice Please Enter a Number Between 1 - 8")
            continue

        if operation in ("5","7"):
            num1 = float(input("Enter The Value: "))

            if operation == "5":
                result = sqr(num1)

            else:
                result = sqrt(num1)

        else:

            num1 = float(input("Enter First Value: "))
            num2 = float(input("Enter Second Value: "))

            if operation == "1":
                result = add(num1, num2)

            elif operation == "2":
                result = sub(num1, num2)

            elif operation == "3":
                result = mult(num1, num2)

            elif operation == "4":
                result = div(num1, num2)

            elif operation == "6":
                result = modu(num1, num2)


        print("Result is: ",result)
        
    except ValueError:
        print("\nPlease Enter Integers Only")
