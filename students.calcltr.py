name=(input("enter student name:"))

m1=int(input("enter mark 1:"))
m2=int(input("enter mark 2:"))
m3=int(input("enter mark 3:"))

total=m1+m2+m3
average=total/3

if average<=90:
    Grade= "A"
elif average<=75:
    Grade="B"
elif average<=55:
    Grade="C"
else:
    Grade="fail"



print("name:",name)
print("total:",total)
print("average:",average)
print("grade:",Grade)
    