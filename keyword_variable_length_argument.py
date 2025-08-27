import time
def test_case_3(**x1):         #this argument followed by**
    print(x1)
    print()
    print(type(x1))
    for a1,a2 in x1.items():
        print(a1,":",a2)
if(__name__=="__main__"):
    test_case_3(pid=1001,pname="mobile_1",price=68000,company="oneplus")            #it returns output in key and value format
print()         
time.sleep(2)
print("end of an application")
