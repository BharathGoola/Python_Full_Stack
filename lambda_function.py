import time
if(__name__=="__main__"):
    s1=lambda x1:x1*x1
    print("square of a positive number:",s1(18))
    print("square of a negative number:",s1(-9))
    print("square of a floating number:",s1(225.6))
print()
time.sleep(2)
print("end of an application")

import time
if(__name__=="__main__"):
    max=lambda a,b:a if a>b else b
    min=lambda a,b:a if a<b else b
    print("max object is:",max(1000,9000))
    print("min object is:",min(1000,9000))
print()
time.sleep(2)
print("end of an application")


import time
if(__name__=="__main__"):
    max=lambda a,b,c:a if a>b and a>c else b if b>c else c
    min=lambda a,b,c:a if a<b and a<c else b if a<c else c
    print("max object is:",max(10,20,30))
    print("min object is:",min(10,20,30))
print()
time.sleep(2)
print("end of an application")
    