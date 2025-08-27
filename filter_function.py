import time
def test_case1(list_number):    #name_full_function
    if(list_number%2==1):
        return True
    else:
        return False
if(__name__=="__main__"):
    list_number=[1,2,3,4,5,6,7,8,9]
    l1=list(filter(test_case1,list_number))
    print(l1)
    for x1 in l1:
        print("odd numbers are:",x1)
print()
time.sleep(2)
print("end of an application")

import time
if(__name__=="__main__"):    #name_less_function
    list_number=[1,2,3,4,5,6,7,8,9]
    l1=list(filter(lambda x1:x1%2==1,list_number))
    print(l1)
    print()
    for x1 in l1:
        print("odd numbers are:",x1)
print()
time.sleep(2)
print("end of an application")