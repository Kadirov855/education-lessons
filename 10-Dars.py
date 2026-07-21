def calculator():
    try:
        num1 = float(input("First number: "))
        op = input("Operator (+ - * /): ")
        num2 = float(input("Second number: "))

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            result = num1 / num2
        else:
            print("Unknown operator")
            return

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers")
    except ZeroDivisionError:
        print("Cannot divide by zero")

calculator()