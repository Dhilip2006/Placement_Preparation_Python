#DAY 3 - LIST

def input_list():
    n = int(input("Enter the number of elements: "))
    lst1 = []

    for i in range(n):
        lst1.append(int(input("Enter the element: ")))

    for i in lst1:
        print("The element : ",i)

    print("List 1: ",lst1)

    pos = int(input("Enter the position of the element to be inserted: "))
    ins_element = int(input("Enter the element to be inserted: "))

    lst1.insert(pos,ins_element)
    print("Updated list: ",lst1)

    lst2 = list(map(int,input("Enter the elements separated by space: ").split()))
    print("List 2: ",lst2)

input_list()


def max_in_list():

    n = int(input("Enter the number of elements: "))
    lst = []

    for i in range(n):
        lst.append(int(input()))
    print("List : ",lst)
    max = lst[0]

    for i in lst:
        if i>max:
            max = i

    print("Maximum element of the list is ",max)

max_in_list()


def ascending_order():

    n = int(input("Enter the number of elements: "))
    lst = []

    for i in range(n):
        lst.append(int(input()))

    print("List : ",lst)
    ordered_list = []

    for i in range(len(lst)):
        min = lst[0]
        for j in lst:
            if j<min:
                min = j

        ordered_list.append(min)
        lst.remove(min)

    print("Ascending order of the list is : ",ordered_list)

ascending_order()