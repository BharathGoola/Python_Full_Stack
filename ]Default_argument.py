import time
#def test_product_case(pid=1001,pname,price,company):   #syntax error
def test_product_case(pname,price,company,pid=1001):
    print("pid is:",pid)
    print("pname is:",pname)
    print("price is:",price)
    print("company is:",company)
if(__name__=="__main__"):
    test_product_case("mobile_1",65000,"oneplus")
print()
time.sleep(2)
print("end of an application")

    
