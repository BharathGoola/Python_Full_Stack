import time
d1={number:number*number for number in range(1,11)}
print(d1)
print(type(d1))
print("number","===","square of a number")
print("=================================")


for a1,a2 in d1.items():
    print(a1,"===",a2)
print()
time.sleep(2)
print("end of an application")




