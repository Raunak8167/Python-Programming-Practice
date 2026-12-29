#check even or odd
def main():
    x=int(input("Enter a number: "))
    if isEven(x):
        print("It's an even number!")
    else:
        print("It's a odd number!")
        
def isEven(a):
        return True if a%2==0 else False
main()