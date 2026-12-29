# DAY - 9 - OOPS - Classess and Objects - Constructor and its types

class Form:
    name = "Ravi"
    roll_no = 26
    mark = 89
    def football(self):
        print("Player")
    def marks(self):
        print(self.mark)

s1 = Form()
s2 = Form()
s1.football()
s2.mark = 45
s2.marks()



class Detail:

    def display_details(self):
        print("Name:", self.name)
        print("Department:",self.dept)
        print("Mobile Number:",self.mobile_no)
        print("Marks:",self.marks)
        print()

s1 = Detail()
s1.name = "Ravi"
s1.roll_no = 34
s1.marks = 78
s1.dept = "AI&DS"
s1.mobile_no = 9876543210


s2 = Detail()
s2.name = "Ajay"
s2.roll_no = 7
s2.marks = 89
s2.dept = "CSE"
s2.mobile_no = 8976543212


s3 = Detail()
s3.name = "Naveen"
s3.roll_no = 45
s3.marks = 45
s3.dept = "AI&DS"
s3.mobile_no = 8776533223


s1.display_details()
s2.display_details()
s3.display_details()


class Student:

    def __init__(self):
        print("Object is created!!!")

    def display_details(self):
            print("Name:", self.name)
            print("Department:",self.dept)
            print("Mobile Number:",self.mobile_no)
            print("Marks:",self.marks)
            print()

    def get_values(self):
         self.name = input("Enter your Name: ")
         self.roll_no = int(input("Enter your Roll Number: "))
         self.dept = input("Enter the Department: ")
         self.mobile_no = int(input("Enter your mobile number: "))
         self.marks = int(input("Enter your Marks: "))
         print()

s1 = Student()

s1.get_values()
s1.display_details()

s2 = Student()

s2.get_values()
s2.display_details()



import copy

class Student:

    def __init__(self):
        print("Object is created!!!")

    def display_details(self):
        print("Name:", self.name)
        print("Department:", self.dept)
        print("Mobile Number:", self.mobile_no)
        print("Marks:", self.marks)
        print()

    def get_values(self):
        self.name = input("Enter your Name: ")
        self.roll_no = int(input("Enter your Roll Number: "))
        self.dept = input("Enter the Department: ")
        self.mobile_no = int(input("Enter your mobile number: "))
        self.marks = int(input("Enter your Marks: "))
        print()


s1 = Student()
s1.get_values()

print("Student Details:")
s1.display_details()

s2 = copy.copy(s1)

print("Copy Details:")
s2.display_details()

s3 = copy.deepcopy(s1)

print("Deep Copy Details:")
s3.display_details()