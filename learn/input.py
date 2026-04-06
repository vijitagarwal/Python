# You can take multiple values in a single line, separated by spaces. Python allows splitting them using .split().
x, y = input("Enter two numbers separated by space: ").split()
print("First number:", x)
print("Second number:", y)

a=list(input("list1: ").split())
b=list(input("list2: ").split()) #split function allows taking input of more than one character
for i in b:
    a.append(i)
print("final List: ", a)