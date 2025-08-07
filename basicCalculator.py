def calculator():

    num1=float(input("Emter first number:"))
    operator=input("Enter operator (+,-,*,/):")
    num2=float(input("Enter second number:"))
     
    if operator=='+':
        print("Result:",num1+num2)
    elif operator=='-':
        print("Result:",num1-num2)
    elif operator=='*':
        print("Result:",num1*num2)
    elif operator=='/':
        if num!=0:
            print("Result:",num1/num2)
        else:
            print("Error:Division by Zero")
    else:
        print("Invalid operator")


calculator()
    
