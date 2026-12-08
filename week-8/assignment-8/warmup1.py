
while True:
    try:
        user_number = input("Please enter a number: ")
        print(f"You entered: {float(user_number):.1f}")
        break
    except ValueError:
        print("That's not a valid number. Try again.")