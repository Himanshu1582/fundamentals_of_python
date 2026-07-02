# oop => object orientation programming to map with real world scenarios,we started using objects in code
# procedural coding 

'''a= 10
b = 20 

sum = a+b
print(sum)

diffrence = (a-b)
print (diffrence)

a= 20
b = 300 

sum = a+b
print(sum)

diffrence = (a-b)
print (diffrence)

a= 60
b = 20 

sum = a+b
print(sum)

diffrence = (a-b)
print (diffrence)'''

# function based programming => reusability increase + redundancy will reduce

'''def cal_sum(a,b):
    sum = a+b
    print(sum)
    return sum 

cal_sum(2,5)'''
# object orented programming 

'''class Student:
    college_name = "RGGEC kangra"

#creating objrct(instance) of class

s1 = Student()
print(s1.college_name)

s2 = Student()
print(s2.college_name)'''


'''class car:
    color = "black"
    brand = "jaguar"
    interior = "leather"

car1 = car()
print(car1.color)  
print(car1.brand)
print (car1.interior)  '''

# Constructor
'''all classes have a function called __init__(), which is always excuted when the object is being initiated'''
        
'''class Student:
    def __init__(self):
        print(self)
        print("adding new student in database...")

s1 = Student()
'''

'''class student:
   
    #default constructor 
    def __init__(self):
        pass
    
    # parameterized constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database...")
        
s1 = student("himanshu", 50)
print(s1.name, s1.marks)

s2 = student("dipanshu", 55)
print(s2.name, s2.marks)'''


'''class Student:
   
    college_name = "rggec Nagrota"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database...")
        
s1 = Student("himanshu", 50)
print(s1.name, s1.marks)

s2 = Student("dipanshu", 55)
print(s2.name, s2.marks)

print(s2.college_name,s1.college_name)'''


class Student:
    college_name = "rggec Nagrota"


    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def welfcome(self):
        print("welcome students",self.name)

    def get_age(self):
        return self.age
    
    @staticmethod

    def hello():
        print("hello")


s1 = Student("vishali", 20)
s1.welfcome()
print(s1.get_age())
s1.hello()




