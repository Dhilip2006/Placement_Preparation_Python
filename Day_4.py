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


def matrix_addition():

    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter th number of columns: "))
    matrix1 = []

    for i in range(rows):
        row_matrix = []

        for j in range(cols):
            ele = int(input(f"Enter the element [{i}][{j}] for Matrix 1: "))
            row_matrix.append(ele)

        matrix1.append(row_matrix)

    print("Matrix 1:")
    for row in matrix1:
        print(row)

    matrix2 = []

    for i in range(rows):
        row_matrix = []

        for j in range(cols):
            ele = int(input(f"Enter the element [{i}][{j}] for Matrix 2: "))
            row_matrix.append(ele)

        matrix2.append(row_matrix)

    print("Matrix 2: ")
    for row in matrix2:
        print(row)

    result = []

    for i in range(rows):
        row = []

        for j in range(cols):
            results = matrix1[i][j]+matrix2[i][j]
            row.append(results)

        result.append(row)
    print("Addition of Two Matrices:")
    for row in result:
        print(row)
   
matrix_addition()


def matrix_multiplication():

    a_rows = int(input("Enter the number of rows for matrix A: "))
    a_cols = int(input("Enter the number of columns for matrix A: "))
    matrix_a = []

    for i in range(a_rows):
        row_a = []

        for j in range(a_cols):
            ele = int(input(f"Enter the element [{i}][{j}] for Matix A: "))
            row_a.append(ele)

        matrix_a.append(row_a)

    print("Matrix A: ")
    for row in matrix_a:
        print(row)

    b_rows = int(input("Enter the number of rows for matrix B: "))
    b_cols = int(input("Enter the number of columns for matrix B: "))
    matrix_b = []

    for i in range(b_rows):
        row_b = []

        for j in range(b_cols):
            ele = int(input(f"Enter the element [{i}][{j}] for Matix B: "))
            row_b.append(ele)

        matrix_b.append(row_b)
    print("Matrix B: ")

    for row in matrix_b:
        print(row)

    if a_cols != b_rows:
        print("Matrix Multiplication is not possible")

    else:
        result = []

        for i in range(a_rows):
            row = []

            for j in range(b_cols):
                row.append(0)
            result.append(row)

        for i in range (a_rows):
            for j in range (b_cols):
                for k in range(a_cols):
                    result[i][j]+=matrix_a[i][k]*matrix_b[k][j]

        print("Matrix Multiplication:")
        for row in result:
            print(row)

matrix_multiplication()
