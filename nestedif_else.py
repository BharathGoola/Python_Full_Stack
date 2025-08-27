height=int(input("what is your height(in feet)?"))
if height>=3:
    print("you can ride")
    age=int(input("what is your age?"))
    if age<12:
        print("please pay 250.")
    elif age<18:
        print("pay 500")
    else:
        print("pay 1000")
else:
    print("you can't ride")



