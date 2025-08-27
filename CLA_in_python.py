import time
from sys import*
print(argv)
print()
print(type(argv))
print()
s1=0
for x1 in argv[1:]:
    x2=int(x1)
    s1=x2+s1
print("the result_set is:",s1)
print()
time.sleep(2)
print("end of an application")
