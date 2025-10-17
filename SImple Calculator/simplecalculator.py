def main():  
    while True:
        operator = input("Enter an operator (+ - * /) or 'q' to quit: ")

        if operator.lower() == "q":
            print("Goodbye!")
            break

        try:
            num1 = float(input("Enter the 1st number: "))
            num2 = float(input("Enter the 2nd number: "))
        except ValueError:
            print("That's not a number, genius!")
            continue

        def add():
            result = num1 + num2
            print(f"Result: {round(result, 2)}")

        def subtract():
            result = num1 - num2
            print(f"Result: {round(result, 2)}")

        def multiply():
            result = num1 * num2
            print(f"Result: {round(result, 2)}")

        def divide():
            if num2 == 0:
                print("You can't divide by zero, genius!")
            else:
                result = num1 / num2
                print(f"Result: {round(result, 2)}")

        if operator == "+":
            add()
        elif operator == "-":
            subtract()
        elif operator == "*":
            multiply()
        elif operator == "/":
            divide()
        else:
            print("Invalid operator")

if __name__ == "__main__":
    main()