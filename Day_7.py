# DAY - 7 - Pattern programs and Functions - Types of User-defined function and Types of Arguments

def pattern6():

    n = int(input("Enter the number of rows: "))

    for i in range(1,n+1):
        for j in range(1,n+1):
            if i == 1 or i == n or j == 1 or j == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

"""

* * * * * 
*       * 
*       * 
*       * 
* * * * * 

"""

pattern6()


def pattern7():

    n = int(input("Enter the number of rows: "))

    for i in range(1,n+1):
        for j in range(1,n+1):
            if i == 1 or i == n:
                if j == 1 or j == n:
                    print("#", end=" ")
                else:
                    print("*", end=" ")
            elif j == 1 or j == n:
                print("*", end=" ")
            elif i == j or i + j == n+1:
                print("#", end=" ")
            else:
                print(" ", end=" ")
        print()

"""

# * * * #
* #   # *
*   #   *
* #   # *
# * * * #

"""

pattern7()


def pattern8():

    n = int(input("Enter the number of rows: "))

    for i in range(1, n+1):
        if i <= (n+1)//2:
            spaces = i-1
            stars = n-2*(i-1)
        else:
            spaces = n-i
            stars = 2*i-n

        for j in range(spaces):
            print("  ", end="")

        for j in range(stars):
            print("* ", end="")

        print()
                
"""

* * * * *
  * * *
    *
  * * *
* * * * *

"""

pattern8()


def pattern9():

    n = int(input("Enter the number of inputs: "))
    for i in range(n):
        rows = int(input("Enter the number of rows: "))

        for j in range(1, rows+1):
            for k in range(j):
                print(j,end = " ")
            print()
            
"""

1
2 2
3 3 3
4 4 4 4
5 5 5 5 5

"""

pattern9()


def pattern10():

    n = int(input("Enter the number of rows: "))
    for i in range(1,n+1):
        for j in range(1,n+1):
            if j == 1 or j == i or i==n:
                print("*",end = " ")
            else:
                print(" ",end = " ")
        print()

# *
# * *
# *   *
# *     *
# * * * * * 

pattern10()


def max_div_under10():
    n = int(input("Enter a number: "))
    max_div = 1

    for i in range(1, 11):
        if n % i == 0:
            max_div = i
    
    print(max_div)

max_div_under10()


def prettyno_239():

    t = int(input("Enter the number of inputs: "))

    # 1 10 - 3(2,3,9)
    for i in range(t):
        st, end = map(int, input("Enter Start and end numbers (comma-separated): ").split())
        count = 0
        for j in range(st, end + 1):
            if j % 10 in [2, 3, 9]:
                count += 1

        print(count)

prettyno_239()


def sum_two_numbers(a,b):

    # With parameter, without return type
    sum = a+b
    print(f"The sum of {a} and {b} is",sum)

n1 = int(input("Enter value1: "))
n2 = int(input("Enter value2: "))
sum_two_numbers(n1,n2)


def sum_numbers(a,b):

    # With parameter, with return type
    sum = a+b
    return sum

n1 = int(input("Enter value1: "))
n2 = int(input("Enter value2: "))

print(f"The sum of {n1} and {n2}:",sum_numbers(n1,n2))


def add_two_numbers():

    # Without parameter, with return type
    n1 = int(input("Enter value1: "))
    n2 = int(input("Enter value2: "))
    sum = n1+n2
    return sum

print("The sum is ",add_two_numbers())


def add_numbers():

    # Without parameter, without return type
    n1 = int(input("Enter value1: "))
    n2 = int(input("Enter value2: "))
    sum = n1+n2
    print(f"The sum of {n1} and {n2} is",sum)

add_numbers()


def neon_number(n):

    square = n ** 2
    sum = 0

    while square > 0:
        digit = square % 10
        sum += digit
        square //= 10

    if sum == n:
        print(n, "is a Neon number")
    else:
        print(n, "is not a Neon number")

num = int(input("Enter the number: "))

neon_number(num)


def pos_args(a, b):

    # Positional Argument
    print("Sum:", a + b)

pos_args(10, 20)


def keyword_args(a, b):

    # Keyword Argument
    print("Sum:", a + b)

keyword_args(b=20, a=10)


def default_args(a=10, b=20):

    # Defaut Argument
    print("Sum:", a + b)

default_args()


def multi_args(*numbers):

    #Variable-Length argument
    print("Numbers are:",numbers)
    sum = 0
    for i in numbers:
        sum+=i
    print("Sum of numbers: ",sum)

multi_args(10,20,30,40,50)


def duplicates(*list1):

    list2 = []
    repeated = []
    for i in list1:
        if i not in list2:
            list2.append(i)
        else:
            repeated.append(i)
    print("Duplicates: ",repeated)

duplicates(1,2,3,2,1,4,5,6)