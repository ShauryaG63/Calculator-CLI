#Calculator Cli
while True:
    print("Welcome To The Calculator")
    userinput=(input("Enter The Task To Be Performed"))
    if userinput=="exit":
        break
    inputsplit= userinput.split()
    datnum1=type(inputsplit[0])
    datnum2=type(inputsplit[2])
    operator=inputsplit[1]
    try:
        num1=float(inputsplit[0])
        num2=float(inputsplit[2])
    except ValueError:
        print("Error: Invalid input. Please enter numbers only.")
    except IndexError:
        print("Error: Invalid format. Use: number operator number")
    num1=float(inputsplit[0])
    num2=float(inputsplit[2])
    if operator=="+":
        addsum=num1+num2
        print("The Sum Of The Two Numbers Is:",addsum)
    elif operator=="*":
        multisum=num1*num2
        print("The Product Of The Two Numbers Is:",multisum)
    elif operator=="/":
        if num2==0:
            print("Enter Valid Number/Division By 0 Is Not Possible")
        else:
            divsum=num1/num2
            print("The Division Of The Two Numbers Is:",divsum)
    elif operator=="-":
        subsum=num1-num2
        print("The Subtraction Of The Two Numbers Is:",subsum)
    else:
        print("Please Enter A Valid Format, The Valid Format Is for example 2+2,2-2,2x2,2/2")