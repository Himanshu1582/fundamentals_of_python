dict = {
    "name":"keshav",
    "college":"RGGEC",
    "CGPA":6.8,
    "Marks":[68,70,66,64,72]

}

# print(dict)

# print(dict["name"])


# dict ["name"] = "muskan","khushbu","rudraksh"

# print (dict)

# print (dict["name"])

# dict["lastname"] ="sharma","choudhary","nag"

# print (dict)


# null dictionay

# null_dic = {}

# print(null_dic)


student = {

"name": "keshav",
"sub":{
    "vlsi":80,
    "mobile communication":90,
    "CN":99
},
"SEM":6
}

# print(student["sub"]["CN"])
# student ["sub"]["maths"]= 30

# print(student)

# Dictionary methods
""" mydict.keys()
    mydict.values()
    mydict.items()
    mydict.get("key")
    mydict.update(newDict)"""

# print (student.keys())
# print (list(student.keys()))

# print(len(list(student.keys())))

# print (student.values())
# print(list(student.values()))

# print(len(list(student.values())))

#.items give me back the key value pairs in tuple

# print(student.items())


# print(student.get("name"))
# print(student["name"])

student.update({"surname":"koundal"})
print(student)