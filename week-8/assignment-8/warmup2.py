
try:
    numerator = float(input("Please enter the numerator: "))
    denominator = float(input("Please enter the denominator: "))
    result = float(numerator / denominator)
    print(f"{numerator:.2f} ÷ {denominator:.2f} = {result:.2f}")
except ValueError:
    print("Please enter numbers.")
except ZeroDivisionError:
    print("Can't divide by zero - please try a non-zero denominator.")

