import time
T1=(1001,1002,1003,1004,1005)
T2=(2001,2002,2003,2004,2005)
print(T1," ",T2)
print()
l1=list(zip(T1,T2))
print(l1)
print()
time.sleep(2)
print("end of an application")


import time
l1=["pid","pname","price","company"]
l2=[1000,"mobile_1",24000,"samsung"]
print(l1," ",l2)
print()
res1=dict(zip(l1,l2))
print(res1)
print(type(res1))
print()
for a1,a2 in res1.items():
    print(a1,"----",a2)
print()
time.sleep(2)
print("end of am application")
 