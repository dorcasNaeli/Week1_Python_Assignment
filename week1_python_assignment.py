print("Hello, there!\n")

print("Welcome to the Basic Calculator.\nPlease use '+' for addition, '-' for subtraction, '*' for multiplication and '/' for division\n")

calculation = input("Provide your two numbers and your operation, please (eg. 2+3): ")

result = eval(calculation)

print(f'{calculation} = {result}')