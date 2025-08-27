import time
from pickletools import string1

for x1 in range(1,11):
    for y1 in range(1,11):
        print(x1*y1,end=" ")
    print()
print()
time.sleep(2)
print("end of an application")

import time
for x1 in range(1,6):
    for y1 in range(1,11):
        print(x1,"x",y1,"=",x1*y1)
    print()
print()
time.sleep(2)
print("end of an application")







import time
str1=input("enter the string:")
str2=input("enter the string:")
for x1 in str1:
    for y1 in str2:
        print(x1,"==",y1)
print()
time.sleep(2)
print("end pf an application")
