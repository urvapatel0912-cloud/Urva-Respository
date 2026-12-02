
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show_info(self):
        print("name:",self.name ,"age:",self.age)

print("-Student-")

s1= Student("Ali",20)
s2= Student("Marila",22)
s3= Student("Sara",25)

students = [s1,s2,s3]

for s in students:
    s.show_info()
    

