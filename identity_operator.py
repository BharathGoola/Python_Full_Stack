#a=5
#b=5.0
#print(id(a))
#print(id(b))
#print(a is b)

import time
from tabnanny import process_tokens
from time import perf_counter

l1=[1,2,3,4,5]   #list is mutuable
l2=[1,2,3,4,5]
print("list")
print(l1,"",l2)
print("===address===")
print(id(l1))
print(id(l2))
print("===using_identity_operator===")
print(l1 is l2,"",type(l1 is l2))
print(l1 is not l2,"",type(l1 is not l2))
print()
time.sleep(2)
print("end of an application")



l1=(1,2,3,4,5)        #l1 is immutable
l2=(1,2,3,4,5)
print("===list===")
print(l1,"",l2)
print("==address==")
print(id(l1))
print(id(l2))
print("==using_identity_operator")
print(l1 is l2,"",type(l1 is l2))
print(l1 is not l2,"",type(l1 is not l2))
print()
time.sleep(2)
print("end of an application")




l1=(chr(65),chr(66),chr(67))
l2=(chr(65),chr(66),chr(67))
print("==list==")
print(l1,"",l2)
print("==address==")
print(id(l1))
print(id(l2))
print("==using_identity_operator")
print(l1 is l2,"",type(l1 is l2))
print(l1 is not l2,"",type(l1 is not l2))
print()
time.sleep(2)
print("end of an application")



l1=('A','B','C')
l2=('A','B','C')
print("==list==")
print(l1,"",l2)
print("===address===")
print(id(l1))
print(id(l2))
print("==using_identity_operator")
print(l1 is l2,"",type(l1 is l2))
print(l1 is not l2,"",type(l1 is not l2))
print()
time.sleep(2)
print("end of an application")



