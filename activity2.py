try:
    n=int(input("Enter a numerator: "))
    d=int(input("Enter a denominator: "))
    result=n/d
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Invalid input. Please enter valid integers.")
except Exception as e:
    print("An unexpected error occurred:", e)
finally:
    print("Execution completed.")