try:
    num=int(input("enter a number:"))
    print("square:",num*num)

except ValueError:
    print("enter a valid number:")

try:
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))

    print("result",a/b)

except ZeroDivisionError:
    print("cannot divide by zero")

except ValueError:
    print("enter valid number")

try:
    file=open("data.txt","r")
    print(file.read())

except FileNotFoundError:
    print("file not fund!")

