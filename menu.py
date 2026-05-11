class Calc:
    def __init__(self):
        self.num1=0
        self.num2= 0

    def userinput(self):
            try:
                self.num1 = float(input("Enter first number:"))
                self.num2 = float(input("Enter second number:"))
            except ValueError:
                print("Invalid input! Please enter numbers.")
                self.userinput()

    def add(self):
            return self.num1+self.num2
            
    def sub(self):
            return self.num1-self.num2
        
    def mul(self):
            return self.num1*self.num2
        
    def div(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Cannot divide by zero"

while True:
    print("--menu---")
    print("1. Additon")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5)")

    if choice == '5':
        print("Goodbyee")
        break

    calc = Calc()

    calc.userinput()

    match choice:
        case 1:
            print("Additon is: ",calc.add())
        case 2:
            print("Subtraction is: ",calc.sub())
        case 3:
            print("Multiplicaton is: ",calc.mul())
        case 4:
            print("Division is: ",calc.div())
        case _:
            print("Invalid choice! Please enter 1-5.")
