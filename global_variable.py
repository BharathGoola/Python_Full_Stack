import time
p1={"pid":1001,"pname":"mobile_1","price":38000,"company":"vivo"}  #otside function
def test_case1():
    for x1 in p1.keys():
        print(x1)
def test_case2():
    for x2 in p1.values():
        print(x2)
def test_case3():
    for a1,a2 in p1.items():
        print(a1,"===",a2)
def test_case4():
    print("before_operation",p1)
    p2=p1.popitem()
    print("deleted/removed items:",p2)
    print("after_operation:",p1)
if(__name__=="__main__"):
    test_case1()
    print()
    test_case2()
    print()
    test_case3()
    print()
    test_case4()
    print()
print()
time.sleep(2)
print("end of an application")




import time 
def Test_Case1():
    global Pname
    Pname="Mobile_1"
    print("Pname is:",Pname)
def Test_Case2():
    print("Pname is:",Pname)
def Test_Case3():
    print("Pname is:",Pname)
def Test_Case4():
    print("Pname is:",Pname)
if(__name__=="__main__"):
    Test_Case1()
    print()
    Test_Case2()
    print()
    Test_Case3()
    print()
    Test_Case4()
print()
time.sleep(2)
print("End of an application")

