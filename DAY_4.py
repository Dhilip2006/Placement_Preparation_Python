# DAY 4 - 2D ARRAY

def td_array(): 

    row = int(input("Enter the number of rows: "))
    col = int(input("Enter the number of columns: "))
    matrix = []

    for i in range(row):
        row_elements = []

        for j in range(col):
            element = int(input(f"Enter element at position [{i}][{j}]: "))
            row_elements.append(element)

        matrix.append(row_elements)

    print("The 2D array is:")
    for row in matrix:
        print(row)

td_array()


def transpose_matrix():

    row = int(input("Enter the number of rows: "))
    col = int(input("Enter the number of columns: "))
    matrix = []

    for i in range(row):
        row_matrix = []

        for j in range(col):
            element = int(input(f"Enter the element at position[{i}][{j}]: "))
            row_matrix.append(element)

        matrix.append(row_matrix)

    print("The Matrix is: ")
    for row_ele in matrix:
        print(row_ele)

    transpose = []

    for i in range(col):
        row_matrix = []

        for j in range(row):
            row_matrix.append(matrix[j][i])

        transpose.append(row_matrix)

    print("The Transpose of the Matrix is: ")
    for row_ele in transpose:
        print(row_ele)

transpose_matrix()


def garden_mango_trees():
    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of columns: "))
    garden = []
    pos = int(input("Enter the position of the tree: "))
    for i in range(rows):
        row_matrix = []
        for j in range(cols):
            row_matrix.append(i+1)
        garden.append(row_matrix)
    for row_ele in garden:
        print(row_ele)
garden_mango_trees()


def garden_mango_trees_rowwise():
    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of columns: "))

    garden = []
    pos = int(input("Enter the position of the tree: "))

    num = 1
    for i in range(rows):
        row_matrix = []

        for j in range(cols):
            row_matrix.append(num)
            num += 1

        garden.append(row_matrix)

    for row_ele in garden:
        print(row_ele)

    if pos in garden[1] or pos in garden[rows-2]:
        print("It is a Mango Tree")
    else:
        print("It is not a Mango Tree")

garden_mango_trees_rowwise()


def garden_mango_trees_columnwise():

    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of columns: "))
    
    garden = []
    pos = int(input("Enter the position of the tree: "))
    
    temp1 = 1
    for i in range(rows):
        row_matrix = []
        temp2 = temp1

        for j in range(cols):
            row_matrix.append(temp2)
            temp2 =temp2+rows
    
        garden.append(row_matrix)
        temp1+=1
    
    for row_ele in garden:
        print(row_ele)
    mango_trees = []
    
    for i in range(rows):
        mango_trees.append(garden[i][1])
        mango_trees.append(garden[i][cols-2])

    if pos in mango_trees:
        print("It is a Mango tree")
    else:
        print("It is not a mango tree")

garden_mango_trees_columnwise()
