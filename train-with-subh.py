for i in range (3):


    env = input("Enter the Environment-")

    print("The user input Env is :",env)

    if env == "prod":
        print("Dont deploy on friday")
    elif env == "stg":
        print('Take backup & Test well')
    else:
        print("Safe to deploy any dsy")

    a = int(input("Enter the no. -"))
    b = int(input("Enter the no. -"))

    print("Multiplication is: ",a*b)
    print(type(a))