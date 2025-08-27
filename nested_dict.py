


student_data={
    "bobby":{'age':18,'rollno':38,'course':'python'},
    "ankit":{'age':17,'rollno':44,'course':'java'}
}
print(student_data["bobby"])
print(student_data["bobby"]["rollno"])
student_data["bobby"]["phone_no"]=9948274510
print(student_data["bobby"])
#del student_data["bobby"]["phone_no"]
print(student_data["bobby"].pop("phone_no"))
print(student_data["bobby"])

# nested list in dictionary
travel={
    "telangana":["charminar","ramappa_temple",],
    "gujarat":["somnath","statue of unity"]
}
states=list(travel.keys())
print(states)
print(travel)
print(travel["telangana"])
print(travel["gujarat"])