def calc():
    expr = input("Enter expression: ")
    parts = expr.split()

    if len(parts) != 3:
        print("Use format like: 5 + 3")
        return

    try:
        a = float(parts[0])
        x = parts[1]
        b = float(parts[2])
    except ValueError:
        print("Invalid number")
        return

    if x == "+":
        print(a + b)
    elif x in ["*", "x", "X"]:
        print(a * b)
    elif x == "-":
        print(a - b)
    elif x == "/":
        if b != 0:
            print(a / b)
        else:
            print("can't divide by zero")
    elif x == "%":
        if b != 0:
            print(a % b)
        else:
            print("can't modulo by zero")
    else:
        print("invalid operator")
while True:
    calc()
    while True:

     again = input("calculate again? ")
     if again.lower() in ["yes","y"]:
         break


     elif again.lower()== "no":
        print("calculator shutdown..")
        exit()
     else:
         print("invalid input")


