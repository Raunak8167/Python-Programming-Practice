def palindrome(number, reversed_number):
    if number == 0:
        return reversed_number
    
    reversed_number = reversed_number * 10 + number % 10
    return palindrome(number // 10, reversed_number) 

def main():
    n = int(input("Write a number: "))
    if n >= 0 and n == palindrome(n, 0):
        print("Number is palindrome!")
    else:
        print("Number is not palindrome!")

main()