# DAY 1 - VARIABLES AND OPERATORS

def sum_and_identity():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    sum = num1 + num2
    print("The sum of", num1, "and", num2, "is:", sum)
    print("Address of num1:", id(num1))
    print("Address of num2:", id(num2))
    print(num1 is num2)
    print(num1 is not num2)
sum_and_identity()


def discount():
    item1 = float(input("Enter the price of the first item: "))
    item2 = float(input("Enter the price of the second item: "))
    discount_percent = int(input("Enter the discount percentage: "))

    total_amt = item1 + item2
    discounted = total_amt - (total_amt*(discount_percent/100))
    saved = total_amt-discounted

    print("Total Amount: ", total_amt)
    print("Discounted Price: ",discounted)
    print("Saved Amount: ",saved)
discount()


def midpoint():
    x1 = int(input("Enter x1: "))
    y1 = int(input("Enter y1: "))
    x2 = int(input("Enter x2:"))
    y2 = int(input("Enter y2: "))

    midpoint = ((x1+x2)/2, (y1+y2)/2)
    print("Midpoint of the line segment: ", midpoint)
midpoint()


def ground_fence_and_carpet():
    l = int(input("Enter length: "))    
    b = int(input("Enter breadth: "))
    perimeter = 2 * (l + b)
    print("Required length is ", perimeter, " m")
    area = l * b
    print("Required quantity of carpet is ", area, " sqm")
ground_fence_and_carpet()


def profit():
    w = int(input("Enter Number of paper bags sold: "))
    x = int(input("Enter Selling price per paper bag: "))
    y = int(input("Enter Cost price per paper bag: "))

    profit = (w * x) - (w * y) - 100
    print("Profit : ", profit)
profit()


def team_splitting():
    n = int(input("Enter the number of students: "))
    grp_num = int(input("Enter the number of groups: "))

    left_out = n % grp_num
    students_per_group = n // grp_num

    print("The number of students in each team is ", students_per_group, " and left out is ", left_out)
team_splitting()