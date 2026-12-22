# DAY - 6 - SET, DICTIONARY, PATTERN programs

def valid_password():

    passwd = input("Enter the password: ")
    errors = []
    if len(passwd)!=10:
        errors.append("The password should contain 10 characters")
    if not any(ch.isupper() for ch in passwd):
        errors.append("The password should contain atleast 1 Upper case")
    if not any(ch.islower() for ch in passwd):
        errors.append("The password should contain atleast 1 Lower case")
    if not any(ch.isdigit() for ch in passwd):
        errors.append("The password should contain atleast 1 number")
    if not any(ch.isalnum() for ch in passwd):
        errors.append("The password should contain atleast 1 special character")

    if len(errors)==0:
        print("The password satisfies the pre-defined conditions")
    else:
        print("The password does not satisfies: ")
        for i in errors:
            print(i)
    
valid_password()


def set_methods():

    set1 = {1,2,3,4}
    set2 = {3,4,5,6}
    print("Set 1:",set1)
    print("Set 2:",set2)
    print("Union:",set1 & set2)
    print("Intersection:",set1 | set2)
    print("Difference:",set1 - set2)

set_methods()


def set_input():

    lst1 = []
    n = int(input("Enter the number of elements: "))
    for i in range(n):
        lst1.append(int(input(f"Enter the element {i}: ")))
    set1 = set(lst1)
    print("Set :",set1)

set_input()


def dictionary():

    dict1 = {"Name" : "Ajay", "Age": 20, "Mark" : 89}
    print(dict1["Name"])
    dict1.update({"Name":"Kumar"})
    print(dict1)

dictionary()


def dictionary_input():

    dict1 = {}
    pairs = int(input("Enter the number of key-value pairs: "))
    for i in range(pairs):
        key = input("Enter the key name: ")
        value = input("Enter the value: ")
        dict1.update({key:value})
        #dict1[key] = value
    print("Dictionary:",dict1)

dictionary_input()


def nested_dictionary():

    dict1 = {}

    dicts = int(input("Enter the number of dictionaries: "))

    for i in range(dicts):

        sub_dict = {}

        pairs = int(input(f"Enter the number of key-value pairs for {i+1}th dictionary: "))

        for j in range(pairs):
            key = input("Enter the key name: ")
            value = input("Enter the value: ")
            sub_dict[key] = value

        key2 = int(input("Enter the key for sub-dictionary: "))

        if key2 not in dict1:
            dict1[key2] = sub_dict
        else:
            print("Key already exists, Dictionary not added.")

    print("Nested Dictionary:")
    print(dict1)

nested_dictionary()


def pattern1():

    n = int(input("Enter the number of rows: "))
    for i in range(1,n+1):
        for j in range(1,i):
            print(" ",end = " ")
        for k in range(1,n-(i-1)+1):
            print("*",end = " ")
        print()

    """

    ***
     **
      *

    """

pattern1()


def pattern2():
    n = int(input("Enter the number of rows: "))

    for i in range(1, n+1):
        for j in range(1, n-i+1):
            print(" ", end=" ")
        
        for k in range(1, i+1):
            print("*", end=" ")
        
        print()

    """

        * 
      * * 
    * * * 

    """

pattern2()


def pattern3():

    n = int(input("Enter the number of rows: "))

    for i in range(1,n+1):
        if i<= n//2+1:
            stars = i
        else:
            stars = n-i+1

        for j in range(1,stars+1):
            print("*",end = " ")
        print()

    """

    *
    * *
    * * *
    * *
    *
    
    """

pattern3()


def pattern4():

    n = int(input("Enter the number of rows: "))
    for i in range(1,n+1):
        if i <=n//2+1:
            spaces = i-1
            stars = (n//2+1)-i+1
        else:
            spaces = n-i
            stars = i-(n//2+1)+1
        for j in range(spaces):
            print(" ",end = " ")
        for k in range(stars):
            print("*",end = " ")
        print()
"""

* * *
  * *
    *
  * *
* * *

"""

pattern4()


def pattern5():
    n = int(input("Enter the number of rows: "))

    for i in range(1,n+1):
        if i<=n//2+1:
            spaces = n//2+1 - i
            stars = 2*i-1
        else:
            spaces = i-(n//2+1)
            stars = 2*(n-i)+1
        for j in range(1,spaces + 1):
            print(" ",end = " ")
        for k in range(1,stars+1):
            print("*",end = " ")
        print()

"""

    *
  * * *
* * * * *
  * * *
    *

"""
pattern5()