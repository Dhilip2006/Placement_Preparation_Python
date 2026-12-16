# DAY 2 - CONTROL STATEMENTS

def calculate_profit_or_loss():
    price_dozenmango = float(input("Enter the cost price of a dozen mangoes: "))
    selling_price = float(input("Enter the price at which 1 mango is being sold: "))

    total_selling_price = selling_price * 12

    if total_selling_price > price_dozenmango:
        profit = total_selling_price - price_dozenmango
        print("Profit =", profit)
    elif total_selling_price < price_dozenmango:
        loss = price_dozenmango - total_selling_price
        print("Loss =", loss)
    else:
        print("No profit, No loss")
calculate_profit_or_loss()


def find_age_by_last_two_digits():
    year_of_birth = int(input("Enter the last two digits of your year of birth: "))
    current_year = int(input("Enter the last two digits of the current year: "))
    if current_year < year_of_birth:
        age = (100 - year_of_birth)+current_year
    else:
        age = current_year - year_of_birth
    print("Your age is:", age)
find_age_by_last_two_digits()


def match_case():
    day = int(input("Enter the day (1-7):"))
    match day:
        case 1:
            print("Monday")
        case 2:     
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4:
            print("Thursday")
        case 5:
            print("Friday")
        case 6:
            print("Saturday")
        case 7:
            print("Sunday")
        case _:
            print("Invalid day")
match_case()


def fibonacci_series():
    n = int(input("Enter the number of terms: "))
    a,b = 0,1
    for i in range(n):
        print(a, end = " ")
        a,b = b,a+b
fibonacci_series()


def sum_of_digits():
    num = int(input("Enter a number: "))
    sum = 0
    while num > 0:
        digit = num%10
        sum+=digit
        num//=10
    print("Sum of digits:", sum)
sum_of_digits()


def friendly_pair():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    sum1 = 0
    sum2 = 0

    for i in range(1, num1+1):
        if num1 % i == 0:
            sum1 += i


    for i in range(1, num2+1):
        if num2 % i == 0:
            sum2 += i
    
    if sum1/num1 == sum2/num2:
        print(num1, "and", num2, "are friendly pairs.")
    else:
        print(num1, "and", num2, "are not friendly pairs.")

friendly_pair()


def squaring_pattern():
    n = int(input("Enter the number of term: "))
    start = 4
    for i in range(1,n+1):
        print(start, end = " ")
        start+=i**2
squaring_pattern()


def heating_time():
    n = int(input("Enter the number of items: "))
    single_item_time = float(input("Enter the single item heating time: "))
    if n == 2:
        recommended_time = single_item_time + single_item_time*0.5
        print("The recommended heating time is ", f"{recommended_time:.2f}")
    elif n == 3:
        recommended_time = single_item_time*2
        print("The recommended heating time is ", f"{recommended_time:.2f}")
    else:
        print("Number of items is more")
heating_time()


def palindrome():
    n = int(input("Enter a number: "))
    original = n    
    reverse = 0
    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n //= 10
    if original == reverse:
        print(original, "is a palindrome.")
    else:
        print(original, "is not a palindrome.")
palindrome()


def mango_tree():

    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of columns: "))
    n = int(input("Enter the position of the tree: "))

    col = (n - 1) // rows

    if col == 1 or col == cols - 2:
        print("It is a mango tree")
    else:
        print("It is not a mango tree")
mango_tree()
