n = int(input("Write down your marks out of 100: \n"))
if n < 0 or n > 100:
    print("Write a number between 0-100")
elif n >= 90:
    print("Grade O")
elif n >= 80:
    print("Grade A+")
elif n >= 70:
    print("Grade A")
elif n >= 60:
    print("Grade B")
elif n >= 50:
    print("Grade C")
elif n >= 40:
    print("Grade D")
elif n >= 33:
    print("Grade E")
else:
    print("Grade F")
