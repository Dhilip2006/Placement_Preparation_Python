#DAY 3 - Additional Programs of DAY 2

def mango_tree():
    #Other type of mango tree problem
    #last column and 2nd row

    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of columns: "))
    n = int(input("Enter the position of the tree: "))

    col = (n - 1) // rows

    if col == cols -1 or n%rows == 2:
        print("It is a mango tree")
    else:
        print("It is not a mango tree")

mango_tree()


def strong_number():

    n = int(input("Enter the number: "))
    original = n
    sum = 0

    while n > 0:
        digit = n % 10
        fact = 1

        for i in range(1, digit + 1):
            fact = fact * i

        sum += fact
        n = n // 10

    if original == sum:
        print("Strong Number")
    else:
        print("Not Strong Number")

strong_number()


def happy_number():

    n = int(input("Enter the number: "))
    temp = n

    while temp != 1 and temp != 4:
        sum = 0

        while temp > 0:
            digit = temp % 10
            sum += digit ** 2
            temp //= 10

        temp+=sum

    if sum == 1:
        print(n, "is a happy number.")
    else:
        print(n, "is not a happy number.")

happy_number()


def abundant_number():

    n = int(input("Enter the number: "))
    sum = 0

    for i in range(1, n):
        if n % i == 0:
            sum += i

    if sum > n:
        print(n, "is an abundant number.")
    else:
        print(n, "is not an abundant number.")

abundant_number()


def prime_number():
    
    n = int(input("Enter a number: "))

    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                print(n,"is not a Prime Number")
                break
        else:
            print(n,"is a Prime Number")

    else:
        print(n,"is not a Prime Number")

prime_number()


def armstrong_number():
    
    n = int(input("Enter the number: "))
    original = n
    sum = 0
    pow = len(str(n))

    while n > 0:
        digit = n % 10
        sum += digit ** pow
        n //= 10

    if original == sum:
        print(original, "is an Armstrong number.")
    else:
        print(original, "is not an Armstrong number.")

armstrong_number()


def neon_number():

    n = int(input("Enter the number: "))
    square = n ** 2
    sum = 0

    while square > 0:
        digit = square % 10
        sum += digit
        square //= 10

    if sum == n:
        print(n, "is a Neon number.")
    else:
        print(n, "is not a Neon number.")

neon_number()


def perfect_number():

    n = int(input("Enter the number: "))
    sum = 0

    for i in range(1, n):
        if n % i == 0:
            sum += i

    if sum == n:
        print(n, "is a Perfect number.")
    else:
        print(n, "is not a Perfect number.")

perfect_number()