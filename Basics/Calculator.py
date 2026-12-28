# Get two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\n--- Arithmetic Results ---")

# 1. Addition (+)
print(f"Addition ({num1} + {num2}): {num1 + num2}")

# 2. Subtraction (-)
print(f"Subtraction ({num1} - {num2}): {num1 - num2}")

# 3. Multiplication (*)
print(f"Multiplication ({num1} * {num2}): {num1 * num2}")

# 4. Exponentiation (**)
print(f"Exponentiation ({num1} ** {num2}): {num1 ** num2}")

# Division operations require checking that the second number isn't zero
if num2 != 0:
    # 5. Division (/)
    print(f"Division ({num1} / {num2}): {num1 / num2}")
    
    # 6. Floor Division (//)
    print(f"Floor Division ({num1} // {num2}): {num1 // num2}")
    
    # 7. Modulo (%)
    print(f"Modulo ({num1} % {num2}): {num1 % num2}")
else:
    print("Division, Floor Division, and Modulo: Cannot divide by zero.")
