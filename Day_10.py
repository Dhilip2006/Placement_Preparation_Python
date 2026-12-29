# DAY - 10 - SCOPE OF VARIABLES, Encapsulation, Inheritance

# Private Variable

class Details:

    def __init__(self,rollno,marks):
        self.__rollno = rollno
        self.marks = marks

    def getroll(self):
        return self.__rollno

    def setroll(self,r):
        self.__rollno = r
s1 = Details(25,70)
print(s1.getroll()) 

s1.setroll(32)
print(s1.getroll())


#  Protected Variable

class Details_Prot:

    def __init__(self,rollno,marks):
        self._rollno = rollno
        self.marks = marks

    def getroll(self):
        return self._rollno

    def setroll(self,r):
       self._rollno = r

s1 = Details_Prot(25,70)
print(s1.getroll()) 

s1.setroll(32)
print(s1.getroll())
print(s1._rollno)


# Public Variable

class Details_Pub:

    def __init__(self,rollno,marks):
        self.rollno = rollno
        self.marks = marks

    def getroll(self):
        return self.rollno

    def setroll(self,r):
        self.rollno = r

s1 = Details_Pub(25,70)
print(s1.getroll()) 

s1.setroll(32)
print(s1.getroll())
print(s1.rollno)



# College - no. of students,college name , no. of dept,no. of staffs- Public : college yearly income,fees - Private 

class College:

    def __init__(self,n,name,dept,staffs,inc,fees):
        self.n = n
        self.name = name
        self.dept = dept
        self.staffs = staffs
        self.__inc = inc
        self.__fees = fees

    def getroll(self):
        print("College Name:",self.name)
        print("Number of Students:",self.n)
        print("Number of Staffs",self.staffs)
        print("Number of Department:",self.dept)
        print("Annual Income of the college:",self.__inc)
        print("Fees:",self.__fees)

    def update_inc(self,chinc):
        self.__inc+=chinc

clg1 = College(2000,"KGiSL Institute of Technology",10,200,240000000,120000)
clg1.getroll()

print()

# clg1.update_inc(int(input("Enter amount to add to Income: ")))
# print()
# print("Details after updating Income")
# print()
# clg1.getroll()

# # Name Mangling

# print()
# print("Displaying Private variable without any functions")
# print(clg1._College__inc)


# Single inheritance 

class Parent:
    mobile = 9876543210
    bank_balance = 100891
    def withdraw(self,n):
        self.bank_balance-=n
        print(f"Bank balance after withdrew ${n} is {self.bank_balance}")

class Child(Parent):
    name = "Ajay"
    age = 23

    def details(self):
        print("Name: ",self.name)
        print("Age: ",self.age)

p1 = Parent()
p1.withdraw(1)
c1 = Child()
print("Mobile Number of the Parent: ",c1.mobile)


# Multilevel Inheritance

class Grandparent:
    mobile = 9876543210
    house = "Own House"
    property_value = 2500000

    def display_property(self):
        print("House:", self.house)
        print("Property Value:", self.property_value)


class Parent(Grandparent):
    bank_balance = 100891
    car = "Hyundai"

    def withdraw(self, n):
        self.bank_balance -= n
        print(f"Bank balance after withdrawing ${n} is ${self.bank_balance}")


class Child(Parent):
    name = "Ajay"
    age = 23

    def details(self):
        print("Name:", self.name)
        print("Age:", self.age)

c1 = Child()

print("Mobile Number:", c1.mobile)
c1.display_property()

print("Bank Balance:", c1.bank_balance)
print("Car:", c1.car)
c1.withdraw(1000)

c1.details()


# Multiple Inheritance

class Father:
    mobile = 9876543210
    house = "Own House"

    def father_details(self):
        print("Father's Mobile Number:", self.mobile)
        print("House:", self.house)


class Mother:
    jewellery = "Gold Necklace"
    savings = 50000

    def mother_details(self):
        print("Jewellery:", self.jewellery)
        print("Savings:", self.savings)


class Child(Father, Mother):
    name = "Ajay"
    age = 23

    def child_details(self):
        print("Name:", self.name)
        print("Age:", self.age)

c1 = Child()

c1.father_details()

c1.mother_details()

c1.child_details()



# Hierarchical Inheritance

class Parent:
    mobile = 9876543210
    bank_balance = 100891

    def withdraw(self, n):
        self.bank_balance -= n
        print("Bank balance after withdrawal:", self.bank_balance)


class Child1(Parent):
    name = "Ajay"
    age = 23

    def details(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Child2(Parent):
    name = "Arun"
    course = "AI & Data Science"

    def details(self):
        print("Name:", self.name)
        print("Course:", self.course)

c1 = Child1()
c2 = Child2()

print("Child 1 Details")
print("Mobile Number:", c1.mobile)
c1.details()
c1.withdraw(1000)

print()

print("Child 2 Details")
print("Mobile Number:", c2.mobile)
c2.details()
c2.withdraw(2000)



# Hybrid Inheritance

class Parent:
    mobile = 9876543210
    bank_balance = 100891

    def parent_details(self):
        print("Mobile Number:", self.mobile)
        print("Bank Balance:", self.bank_balance)


class Child1(Parent):
    name = "Ajay"
    age = 23

    def child1_details(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Child2(Parent):
    course = "AI & Data Science"
    college = "ABC College"

    def child2_details(self):
        print("Course:", self.course)
        print("College:", self.college)


class GrandChild(Child1, Child2):
    hobby = "Playing Cricket"

    def grandchild_details(self):
        print("Hobby:", self.hobby)

g1 = GrandChild()

g1.parent_details()

g1.child1_details()

g1.child2_details()

g1.grandchild_details()