def safe_division(x, y):
    try:
        return x / y

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except TypeError:
        print("Error: Please enter valid numbers.")


print(safe_division(20, 5))
print(safe_division(10, 0))
print(safe_division(10, "abc"))
