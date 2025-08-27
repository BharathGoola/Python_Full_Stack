#numbers=[2,4,6,3,]
#for i in numbers:
    #square=i**2
    #print(square)
numbers=[2,4,5,6,3]
squares=[]
for i in numbers:
    square=i**2
    squares.append(square)
    print("the list of the squares is:",squares)

    import time

    l1 = [1, 2, 3, 4]
    for x1 in l1:
        print(x1)
    for x1 in range(1, 5):
        print(x1, end=" ")
    print()
    time.sleep(2)
    print("end of an application")


import time
for x1 in range(1,6):
    print(x1,end=" ")
for y1 in range(1,6):
    print(y1)
for z1 in range(1,6):
    print(z1,end=" ")
print()
time.sleep(2)
print("end of an application")