# OOP-style Calculator in Python

# Define a Calculator class
class Calculator:
    # Constructor: initializes the numbers
    def __init__(self):
        self.num1 = 0  # first number
        self.num2 = 0  # second number

    # Method to get input from the user
    def get_input(self):
        try:
            # Ask user for the first and second number
            self.num1 = float(input("Enter first number: "))
            self.num2 = float(input("Enter second number: "))
        except ValueError:
            # Handle non-numeric input
            print("Invalid input! Please enter numbers.")
            self.get_input()  # recursively ask again until valid input

    # Method to add two numbers
    def add(self):
        return self.num1 + self.num2

    # Method to subtract second number from first
    def subtract(self):
        return self.num1 - self.num2

    # Method to multiply two numbers
    def multiply(self):
        return self.num1 * self.num2

    # Method to divide first number by second
    def divide(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            # Handle division by zero
            return "Error: Division by zero"

    # Method to choose operation and perform calculation
    def calculate(self):
        print("\nChoose operation:")
        print("+ Addition")
        print("- Subtraction")
        print("* Multiplication")
        print("/ Division")
        
        # Take operator input from user
        choice = input("Enter operator (+, -, *, /): ")
        
        # match-case acts like switch-case in Java
        match choice:
            case '+':
                print("Result:", self.add())          # call add method
            case '-':
                print("Result:", self.subtract())     # call subtract method
            case '*':
                print("Result:", self.multiply())     # call multiply method
            case '/':
                print("Result:", self.divide())       # call divide method
            case _:
                print("Invalid operator!")            # handle wrong input

# --- Using the Calculator ---
calc = Calculator()    # create object of Calculator
calc.get_input()       # get numbers from user
calc.calculate()       # perform calculation based on chosen operator1