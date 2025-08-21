""" n = number inputed by the user"""
print("This is a programme to print the fibonacci sequence of the number inputed by the user")
while True:
    try:
        n = int(input("Enter the number : "))
        break
    except Exception:
        print("Invalid Input \nPlease input an Integer.")
def fibonacci_sequence(n):
    if n < 0:
        if n == -1:
            return -1
        return (fibonacci_sequence(n+1)) + (fibonacci_sequence(n+2))
    elif n == 1 or n == 0:
        return 1
    return (fibonacci_sequence(n-1)) + (fibonacci_sequence(n-2))
print(f"The Fibonacci sequence of {n} is {fibonacci_sequence(n)}")

print("Thanks for your support!")