import time
def test_case2(*Obj1):          #this argument followed by *
    print(Obj1)
if(__name__=="__main__"):
    test_case2()
    print()
    test_case2(10)
    print()
    test_case2(10,20)
    print()
    test_case2(10,20,30)
    print()
    test_case2(10,20,30,40)
    print()
    test_case2(10,20,30,40,50)            #it returns output in tuple format
    print()
print()
time.sleep(2)
print("end of an application")