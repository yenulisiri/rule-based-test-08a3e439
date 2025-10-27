class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
        print("Calculator initialized.")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"DEBUG: Performing addition: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"DEBUG: Performing subtraction: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"DEBUG: Performing multiplication: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Division by zero is not allowed.")
            return float('nan') # Not a Number to indicate error
        self.result = a / b
        print(f"DEBUG: Performing division: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        print(f"DEBUG: Current result requested: {self.result}")
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator result cleared.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses 1=None):
        self.calculator = calculator
        self.uses 1 = uses 1
    def __init__(self) -> None:
        self.calculator = Calculator()
        print("CalculatorUI initialized with a Calculator instance.")
    def start(self) -> None:
        print("\\n--- Welcome to the Console Calculator ---")
        running = True
        while running:
            self.showMenu()
            choice = input("Enter your choice (0 to exit): ").strip()
            if choice == '0':
                print("Exiting Calculator. Goodbye!")
                running = False
            elif choice in ['1', '2', '3', '4', '5']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please select a valid option from the menu.")
            if running:
                input("Press Enter to continue...")
                print("-" * 40) # Separator for clarity
    def showMenu(self) -> None:
        current_result = self.calculator.getResult()
        print("\\n--- Main Menu ---")
        print(f"Current Result: {current_result:.2f}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear Result")
        print("0. Exit")
        print("-" * 20)
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value_str = input(prompt).strip()
                value = float(value_str)
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        if choice == '5': # Clear operation
            self.calculator.clear()
            print("Result has been cleared.")
            return
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        operation_symbol = ""
        result_val = float('nan') # Initialize with Not a Number
        if choice == '1':
            operation_symbol = "+"
            result_val = self.calculator.add(num1, num2)
        elif choice == '2':
            operation_symbol = "-"
            result_val = self.calculator.subtract(num1, num2)
        elif choice == '3':
            operation_symbol = "*"
            result_val = self.calculator.multiply(num1, num2)
        elif choice == '4':
            operation_symbol = "/"
            result_val = self.calculator.divide(num1, num2)
        if not isinstance(result_val, float) or result_val == float('nan'):
            print(f"Operation failed for {num1} {operation_symbol} {num2}. Please check inputs.")
        else:
            print(f"Result: {num1:.2f} {operation_symbol} {num2:.2f} = {result_val:.2f}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

