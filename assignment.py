# TODO 1: Put your docstring here


NUM_SCORES = 3

first_name = input("Please enter your first name:")

last_name = input("Please enter your last name:")

# Noote: Initialization point for trying to track if there is invalid input
input_error = False

# TODO 2: Add a try/catch here, If the user enters negative numbers or a string for their number inputs, the except path should print an error message
# hint: You can add one around each input, or have 1 around all 4 int inputs - the choice is up to you.
# additional hint - you can delete these comments to make your code more readable if desired.
age = input("Please enter your age:")

# TODO 3: Add a try/catch here, If the user enters negative numbers or a string for their number inputs, the except path should print an error message
score1 = input("Please enter your first assignment score:")

# TODO 4: Add a try/catch here, If the user enters negative numbers or a string for their number inputs, the except path should print an error message
score2 = input("Please enter your second assignment score:")

# TODO 5: Add a try/catch here, If the user enters negative numbers or a string for their number inputs, the except path should print an error message
score3 = input("Please enter your third assignment score:")

# TODO 6: We probably don't want to do these calculations _if_ there is an input error
# hint: try using an if statement to control the flow of code around it
total = score1 + score2 + score3
avg_score = total/NUM_SCORES

# TODO 7: If there is an error print out "Error: Invalid input. Unable to calculate average."
# otherwise (said another way...else) print out the below statement
print(f"{last_name}, {first_name} age: {age} average grade: {avg_score:.2f}")