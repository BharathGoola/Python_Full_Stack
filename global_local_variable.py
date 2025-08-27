import time
pid=1001
def test_case1():
    pname="mobile_1"
    global price
    price=75000
    print("pid is:",pid)
    print("pname is:",pname)
    print("price is:",price)
def test_case2():
    print("pid is:",pid)
    print("price is:",price)
def test_case3():
    print("pid is:",pid)
    print("price is:",price)
    print("pname is:",pname)  #it is local variable so, it has syntax error 
if(__name__=="__main__"):
    test_case1()
    print()
    test_case2()
    print()
    test_case3()
    print()
print()
time.sleep(2)
print("end of an application")