


#def greet(name,subject,dept="cs"):    #dept="cs" is default argument
   # print(f"hi,{name}")
  #  print(f"do you teach {subject}")
 #   print(f"are you from {dept} department?")
#greet("jenny","cs")   #positional argument
#greet(dept="cs",name="jenny")  #keyword argument
#greet("jenny","python","ece") #do  you call the value it cannot default value


def multiply(*numbers):    #this is arbitrary positional argument
    c=1
    for i in numbers:
        c=c*i
    print(f"multiplication is {c}")
multiply(2,3,-6,8)
multiply(2,5,8,9,0,6)


