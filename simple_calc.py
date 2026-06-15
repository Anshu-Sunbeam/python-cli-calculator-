def calc():
    try:
     a = float(input("1st number: "))
    except ValueError:
        print("please type a valid number")
    x = input("operator: ")
    try:
     b = float(input("2nd number: "))
    except ValueError:
       print("please type a valid number")
    if x == "+":
        print(a+b)
    elif x == "*" or x == "X" or x =="x":
        print(a*b)
    elif x == "-":
        print(a-b)
    elif x == "/":
        if b != 0:
            print(a/b)
        else:
            print("cant divide with zero")
    elif x == "%":
        if b != 0:
         print(a%b)
        else:
           print("please put non-zero value")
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
