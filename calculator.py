num1 = float(input("first number: "))
num2 = float (input("second number: "))

choice_var = input("1. add, 2. subtract, 3. multiply, 4. divide,5. reminder,(enter your choice)")
match choice_var:
    case "1":
        print(round(num1 + num2, 2))
    case "2":
        print(round(num1 - num2, 2))
    case "3":
        print(round(num1 * num2, 2))
    case "4":
        print(round(num1 / num2, 2))
    case "5":
        print(num1 % num2)
    case _:
        print("invalid choice")   

    