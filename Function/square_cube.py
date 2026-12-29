def square(n):
    return n * n

def cube(n):
    return pow(n,3)



def main():
    x = int(input("Write the value of x: "))
    print(f"Square of {x} is : ",square(x))
    print(f"Cube of {x} is: ",cube(x))


main()
    