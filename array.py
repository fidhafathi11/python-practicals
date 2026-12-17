x=[2,3,4,5,6,]
print(x.index(4))

x=[2,3,4,5,6,7]
print(5 in x)
print(9 in x)

x=[2,3,4,5,6,3]
print(x.index(3))

x=[2,3,4,2,5,2]
print(x.count(2))

x=[2,3,4,5,6,7]
num=8

if num in x:
    print(True)
else:
    print(False)


x=[2,3,4,5,6,7,8]
print(min(x))


x=[3,2,5,9,8,7]
x.sort()

print(x[1])


x=[5,6,3,4,7,9,10]
print(max(x))

x=[5,6,7,8,9,10]
x.sort()

print(x[-2])