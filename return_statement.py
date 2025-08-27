import time
def test_case1(x1,x2):
    return x1+x2
    return x1-x2
    return x1*x2
    return x1/x2
    return x1//x2
    return x1**x2
    return x1%x2
if(__name__=="__main__"):
    print(test_case1(56,65))
    print()
    print(test_case1(4,6))
    print()
    print(test_case1(7,3))
    print()
    print(test_case1(9,7))
    print()
    print(test_case1(98,40))
    print()
    print(test_case1(10,50))
print()
time.sleep(2)
print("end of an application")



import time
def test_case1(x1,x2):
    return(x1+x2,x1-x2,x1*x2,x1/x2,x1//x2,x1**x2,x1%x2)
if(__name__=="__main__"):
    x1=test_case1(20,25)
    print(x1)
    print
    print(type(x1))
    print()
    for x2 in x1:
        print("NAO_Result is:",x2)
print()
time.sleep(2)
print("end of an application")
