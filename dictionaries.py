from email.contentmanager import raw_data_manager

phone_no={
    'ram':2345,
    'vinay':8976,
    'ankit':7456,
}
print(phone_no)
phone_no['ankit']=1111
print(len(phone_no))
#phone_no2=phone_no.copy()
#print(phone_no2)
#phone_no['vemkat']={2313,3453}
#phone_no['vinay']={'vinay_home:4444','vinay_work;7685'}
#print(phone_no)
#print(phone_no.pop('ankit'))
#            print(phone_no.popitem())
#phone_no.clear()
#print(phone_no)
print(phone_no.keys())
print(phone_no.values())
print(phone_no.items())
for i in phone_no :
    print(i)
    print(phone_no[i])