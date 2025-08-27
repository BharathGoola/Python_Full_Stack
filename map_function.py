import time
def test_case1(x1):
    return x1*x1
if(__name__=="__main__"):
    x1=[1,2,3,4,5,6,7,8,9]
    l1=list(map(test_case1,x1))
    print(l1)
    print()
    for x1 in l1:
        print("square of a number is:",x1)
print()
time.sleep(2)
print("end of an application")

import time
if(__name__=="__main__"):
    x1=[1,2,3,4,5,6,7,8,9]
    l1=list(map(lambda y1:y1*y1,x1))
    print(l1)
    for x1 in l1:
        print("square of an number is:",x1)
print()
time.sleep(2)
print("end of an application")

