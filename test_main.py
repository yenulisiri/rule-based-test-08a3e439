import unittest
from unittest.mock import patch, MagicMock, call
from main import Calculator, CalculatorUI
import io

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract(self):
        result = self.calculator.subtract(10.0, 4.0)
        self.assertEqual(result, 6.0)
        self.assertEqual(self.calculator.getResult(), 6.0)

    def test_multiply(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_divide(self):
        result = self.calculator.divide(20.0, 5.0)
        self.assertEqual(result, 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_divide_by_zero(self):
        result = self.calculator.divide(10.0, 0.0)
        self.assertTrue(result != result)  # Check for NaN
        self.assertTrue(self.calculator.getResult() != self.calculator.getResult()) # Check that result is NaN after division by zero
    
    def test_get_result(self):
        self.calculator.add(5.0, 2.0)
        self.assertEqual(self.calculator.getResult(), 7.0)

    def test_clear(self):
        self.calculator.add(5.0, 2.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_exit(self, mock_stdout, mock_input):
        mock_input.return_value = '0'
        self.ui.start()
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_add(self, mock_stdout, mock_input):
        mock_input.side_effect = ['1', '10', '5', '0']
        self.ui.start()
        self.assertIn("Result: 10.00 + 5.00 = 15.00", mock_stdout.getvalue())
        self.assertIn("Current Result: 15.00", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_subtract(self, mock_stdout, mock_input):
        mock_input.side_effect = ['2', '10', '5', '0']
        self.ui.start()
        self.assertIn("Result: 10.00 - 5.00 = 5.00", mock_stdout.getvalue())
        self.assertIn("Current Result: 5.00", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_multiply(self, mock_stdout, mock_input):
        mock_input.side_effect = ['3', '10', '5', '0']
        self.ui.start()
        self.assertIn("Result: 10.00 * 5.00 = 50.00", mock_stdout.getvalue())
        self.assertIn("Current Result: 50.00", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_divide(self, mock_stdout, mock_input):
        mock_input.side_effect = ['4', '10', '5', '0']
        self.ui.start()
        self.assertIn("Result: 10.00 / 5.00 = 2.00", mock_stdout.getvalue())
        self.assertIn("Current Result: 2.00", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_divide_by_zero(self, mock_stdout, mock_input):
        mock_input.side_effect = ['4', '10', '0', '0']
        self.ui.start()
        self.assertIn("Error: Division by zero is not allowed.", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_clear(self, mock_stdout, mock_input):
        mock_input.side_effect = ['1', '5', '3', '5', '0']
        self.ui.start()
        self.assertIn("Result has been cleared.", mock_stdout.getvalue())
        self.assertIn("Current Result: 0.00", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_invalid_input(self, mock_stdout, mock_input):
        mock_input.side_effect = ['a', '0']
        self.ui.start()
        self.assertIn("Invalid choice. Please select a valid option from the menu.", mock_stdout.getvalue())

    @patch('builtins.input')
    def test_get_number_input_valid(self, mock_input):
        mock_input.return_value = '123.45'
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 123.45)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_get_number_input_invalid(self, mock_stdout, mock_input):
        mock_input.side_effect = ['abc', '456.78']
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 456.78)
        self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_perform_calculation_invalid_input(self, mock_stdout, mock_input):
        mock_input.side_effect = ['1', 'abc', 'def']
        self.ui.performCalculation('1')
        self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_perform_calculation_nan_result(self, mock_stdout, mock_input):
        mock_input.side_effect = ['4', '10', '0']
        self.ui.performCalculation('4')
        self.assertIn("Error: Division by zero is not allowed.", mock_stdout.getvalue())
        self.assertIn("Operation failed for 10.0 / 0.0. Please check inputs.", mock_stdout.getvalue())

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_start_flow(self, mock_stdout, mock_input):
        mock_input.side_effect = ['1', '10', '5', '2', '20', '3', '0'] # Add, Subtract, Exit
        self.ui.start()

        expected_calls = [
            call("\n--- Welcome to the Console Calculator ---\n"),
            call('\n--- Main Menu ---\n'),
            call('Current Result: 0.00\n'),
            call('1. Add\n'),
            call('2. Subtract\n'),
            call('3. Multiply\n'),
            call('4. Divide\n'),
            call('5. Clear Result\n'),
            call('0. Exit\n'),
            call('--------------------\n'),
            call("Enter your choice (0 to exit): "),
            call('Enter first number: '),
            call('Enter second number: '),
            call('DEBUG: Performing addition: 10.0 + 5.0 = 15.0\n'),
            call('Result: 10.00 + 5.00 = 15.00\n'),
            call('Press Enter to continue...\n'),
            call('----------------------------------------\n'),
            call('\n--- Main Menu ---\n'),
            call('Current Result: 15.00\n'),
            call('1. Add\n'),
            call('2. Subtract\n'),
            call('3. Multiply\n'),
            call('4. Divide\n'),
            call('5. Clear Result\n'),
            call('0. Exit\n'),
            call('--------------------\n'),
            call("Enter your choice (0 to exit): "),
            call('Enter first number: '),
            call('Enter second number: '),
            call('DEBUG: Performing subtraction: 20.0 - 3.0 = 17.0\n'),
            call('Result: 20.00 - 3.00 = 17.00\n'),
            call('Press Enter to continue...\n'),
            call('----------------------------------------\n'),
            call('\n--- Main Menu ---\n'),
            call('Current Result: 17.00\n'),
            call('1. Add\n'),
            call('2. Subtract\n'),
            call('3. Multiply\n'),
            call('4. Divide\n'),
            call('5. Clear Result\n'),
            call('0. Exit\n'),
            call('--------------------\n'),
            call("Enter your choice (0 to exit): "),
            call("\n--- Main Menu ---\n"),
            call('Current Result: 17.00\n'),
            call('1. Add\n'),
            call('2. Subtract\n'),
            call('3. Multiply\n'),
            call('4. Divide\n'),
            call('5. Clear Result\n'),
            call('0. Exit\n'),
            call('--------------------\n'),
            call("Enter your choice (0 to exit): "),
            call('Exiting Calculator. Goodbye!\n')
        ]

        mock_stdout.assert_has_calls(expected_calls, any_order=False)

if __name__ == '__main__':
    unittest.main()