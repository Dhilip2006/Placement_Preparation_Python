# DAY - 8 - Multiple Keyword Argumentand Recursion function

def count_vowels_cons(str1):

    vowels = 0
    numbers = 0
    cons = 0
    str1 = str1.lower()
    for i in str1:
        if i in ["a","e","i","o","u"]:
            vowels+=1
        elif i>="0" and i<="9":
            numbers+=1
        elif i not in ["a","e","i","o","u"] and i!=" ":
            cons+=1

    print(f"Vowels : {vowels}")
    print(f"Consonants: {cons}")
    print(f"Numbers: {numbers}")

str1 = input("Enter a string: ")
count_vowels_cons(str1)


def multiple_keywordargs(**dict1):

    print("Keys and Values:")
    for i in dict1:
        print(i,end = " ")

    print()

    for i in dict1:
        print(dict1[i],end = "  ")

multiple_keywordargs(Name = "Ajay", Marks = 90, Age = 23, Place = "Coimbatore")


def factorial(num):
    fact = 1

    if num == 1:
        return 1

    else:
         return num*factorial(num-1)

n = int(input("Enter a number: "))
print(f"Factorial of {n} is",factorial(n))


def fibonacci_series(num):

    if num == 1:
        return 0
    elif num == 2:
        return 1
    else:
        return fibonacci_series(num-1)+fibonacci_series(num-2)

n = int(input("Enter the number of terms: "))

for i in range(1,n+1):
    print(fibonacci_series(i),end = " ")