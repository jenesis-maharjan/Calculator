class Calculator:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0

    # Get input from user (instance method)
    def get_input(self):
        try:
            self.num1 = float(input("Enter first number: "))
            self.num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers.")
            self.get_input()

    # Instance methods
    def add(self):
        return self.num1 + self.num2

    def subtract(self):
        return self.num1 - self.num2

    # Static methods → independent of object
    @staticmethod
    def multiply(x, y):
        return x * y

    @staticmethod
    def divide(x, y):
        if y != 0:
            return x / y
        else:
            return "Error: Division by zero"


# --- Menu-driven loop ---
calc = Calculator()

while True:
    print("\n--- Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '5':
        print("Exiting calculator. Goodbye!")
        break

    calc.get_input()  # get numbers from user

    match choice:
        case '1':
            print("Result:", calc.add())        # instance method
        case '2':
            print("Result:", calc.subtract())   # instance method
        case '3':
            print("Result:", Calculator.multiply(calc.num1, calc.num2))  # static method
        case '4':
            print("Result:", Calculator.divide(calc.num1, calc.num2))    # static method
        