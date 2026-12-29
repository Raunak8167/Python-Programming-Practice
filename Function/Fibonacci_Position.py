def fibonacci(n):
    # Base cases: first two numbers in the sequence are 0 and 1
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # Recursive case: sum of the two preceding numbers
    return fibonacci(n - 1) + fibonacci(n - 2)

def main():
    n = int(input("Enter position (n): "))
    
    if n < 0:
        print("Please enter a non-negative integer.")
    else:
        print(f"Fibonacci number at position {n} is {fibonacci(n)}")

main()
