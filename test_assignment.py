import pytest
import importlib
from unittest.mock import patch



def test_final_print():
    with patch('builtins.input', side_effect=["John", "Smith", 26, 98, 99, 96]):
        with patch('builtins.print') as mock_print:
            import assignment
            expected_output = "Smith, John age: 26 average grade: 97.67"
            try:
                mock_print.assert_called_with(expected_output)
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["John", "Smith", 26, 98, 99, 96]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student: Please check the formatting and calculation of the average grade; as well as spaces."
                ) from e

def test_final_print_even():
    with patch('builtins.input', side_effect=["Even", "Stevens", 27, 90, 90, 90]):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment) #Note to grader: This helps it re-execute
            expected_output = "Stevens, Even age: 27 average grade: 90.00"
            try:
                mock_print.assert_called_with(expected_output)
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["Even", "Stevens", 27, 90, 90, 90]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student: Please check the formatting and calculation of the average grade; as well as spaces."
                ) from e

def test_final_print_error_age():
    with patch('builtins.input', side_effect=["Even", "Stevens", "twenty-seven", 90, 90, 90]):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment) #Note to grader: This helps it re-execute
            expected_output = "Error: Invalid input. Unable to calculate average."
            try:
                mock_print.assert_called_with(expected_output)
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["Even", "Stevens", "twenty-seven", 90, 90, 90]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student: Please check your try/catch statements to make sure they are properly placed.\n"
                    "Maybe you forgot to test casting age to an integer?"
                ) from e

def test_final_print_error_score1():
    with patch('builtins.input', side_effect=["Even", "Stevens", 27, "nintey", 90, 90]):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment) #Note to grader: This helps it re-execute
            expected_output = "Error: Invalid input. Unable to calculate average."
            try:
                mock_print.assert_called_with(expected_output)
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["Even", "Stevens", 27, "nintey", 90, 90]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student: Please check your try/catch statements to make sure it catches strings."
                ) from e
            
def test_final_print_error_score2():
    with patch('builtins.input', side_effect=["Even", "Stevens", 27, 90, -90, 90]):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment) #Note to grader: This helps it re-execute
            expected_output = "Error: Invalid input. Unable to calculate average."
            try:
                mock_print.assert_called_with(expected_output)
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["Even", "Stevens", 27, 90, -90, 90]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student: Please check your try/catch statements ensure it catches negative numbers."
                ) from e

if __name__ == "__main__":
    pytest.main()