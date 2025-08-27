import time
def test_case1(pid,pname,price,company):  #formal parameter
    print("pid is:",pid)
    print("pname is:",pname)
    print("price is:",price)
    print("company is:",company)
if(__name__=="__main__"):
    test_case1(1001,"mobile_1",98000,"samsung")   #actual parameter
print()
time.sleep(2)
print("end of an application")