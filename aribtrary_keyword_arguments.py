def info_person(*args,**kwargs):
    for key,value in kwargs.items():
        print(key, value)
    print(args)
info_person(38,40,name="Bharath",age="17",dept="cse")
info_person(44,41,name="ankit",dept="cse")



