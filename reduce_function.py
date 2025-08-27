import time
from functools import*
def test_case1(x1,x2):                     #name_full_function
    return x1+x2
if(__name__=="__main__"):
    emp_salries=[19000,22000,23000,48000,98000,145000]
    l1=reduce(test_case1,emp_salries)
    print("sum of salaries:",l1)
print()
time.sleep(2)
print("end of an application")


import time
from functools import*
if(__name__=="__main__"):
    emp_salries=[56000,145000,245000,360000,870000]
    t1=reduce(lambda x1,x2:x1+x2,emp_salries)
    print("sum of salaries are:",l1)
print()
time.sleep(2)
print("end of an application")