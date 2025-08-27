import time
import csv
with open("IHUB_IT_1.csb","w",newline="")as f:
    obj1=csv.writer(f)
    obj1.writerow(["pid","pname","price","company","m_date","exp_date"])
    n=eval(input("Enter the number of rows:"))
    for x1 in range(n):
         pid=int(input("Enter the pid:"))
         pname=input("Enter the pname:")
         price=float(input("Enter the price:"))
         company=input("Enter the Company:")
         m_date=input("Enter the m_date:")
         exp_date=input("Enter the exp_date:")
         print()
         print("A csv file is succesfully created....")
   
print()
time.sleep(2)


print("End of an application")