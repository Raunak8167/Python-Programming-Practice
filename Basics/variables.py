#input = takes the input
#stip = removes the extra space
#title = capatilize every title of the word give
#captilize() = captilize only the first letter
name = input("Write your name: ").strip().title()

#first, last = name.split(" ") = this will sperate the first name and last name of the user
#then if you type first or last instead of name it will only print first name and the last name 
#of the user respectively.

#Say hello to the user
print(f"Hello, {name}")
