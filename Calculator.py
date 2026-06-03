while True:
    num1 = int(input("Enter number 1:"))
    num2 = int(input("Enter number 2:"))
    sign = input("Enter the sign:")
    if sign == "+":
        print(num1 + num2)
    elif sign == "-":
        print(num1 - num2)
    elif sign == "*":
        print(num1*num2)
    elif sign == "/":
        if num2 == 0:
            raise Exception ("Number 2 cannot be zero")
        else:
            print(num1/num2)
    else:
        print("Invalid Sign")
