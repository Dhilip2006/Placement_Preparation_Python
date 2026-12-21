#DAY - 5 - Jagged Array

def jagged_array():

    row = int(input("Enter the number of rows: "))
    matrix1 = []

    for i in range(row):
        col = int(input(f"Enter the number of columns for row {i}: "))
        row_matrix = []

        for j in range(col):
            row_matrix.append(int(input(f"Enter the element [{i}][{j}]: ")))
        matrix1.append(row_matrix)

    print("Jagged Array: ")
    print(matrix1)

    for i in range(row):
        for j in range(len(matrix1[i])):
            print(f"Element [{i}][{j}]: ",matrix1[i][j])

    """
    Another method to access the elements
    for i in matrix1:
        for j in i:
            print("Element ",j)
    """

jagged_array()

#STRINGS

def reverse_str():

    str1 = input("Enter the String: ")
    rev = ""
    for i in range(len(str1)-1,-1,-1):
        rev+=str1[i]
    print("Reversed String: ",rev)

reverse_str()


def str_slice():

    str1 = input("Enter the String: ")
    st = int(input("Enter the Starting index: "))
    end = int(input("Enter the End index: "))
    print(f"Elements from {st} {end}: ",str1[st:end])

str_slice()


def multiline_str():

    str1 = 'This is "Python" code'
    print(str1)
    print("Length of Str1: ",len(str1))
    str2 = '''This is "Python class" Day - 5
Today topic is Strings '''
    print(str2)
    print("Length of Str2: ",len(str2))

multiline_str()

def count_words_vowels():

    str1 = input("Enter the String: ")
    list1 = str1.split()
    print("The number of words in the String is ",len(list1))
    vowels = "aeiou"
    count = 0
    for i in str1.lower():
        if i in vowels:
            count+=1
    print("The number of vowels in the String is ",count)

    for word in list1:
        vowel_count = 0

        for ch in word.lower():
            if ch in vowels:
                vowel_count += 1

        print("Vowels in", word, "=", vowel_count)

count_words_vowels()


def ascii_values():

    n = input("Enter a character: ")
    print("Ascii value of",n,"is",ord(n))
    m = int(input("Enter a value: "))
    print("Ascii character of",m,"is" ,chr(m))
    o = ' '
    print("Ascii value of space is" ,ord(o))

ascii_values()


def count_vowels_wo_split():

    str1 = input("Enter the String: ")
    list1 = []
    word = ""

    for i in str1:
        if i != " ":
            word += i
        else:
            if word != "":
                list1.append(word)
                word = ""

    if word != "":
        list1.append(word)

    print(list1)
    vowels = "aeiouAEIOU"
    for word in list1:
        count = 0
        for ch in word.lower():
            if ch in vowels:
                count+=1
        print(f"The vowels in {word} is",count)

count_vowels_wo_split()