n = int(input("Enter the number of students: "))
grp_num = int(input("Enter the number of groups: "))

left_out = n%grp_num
students_per_group = n//grp_num

print("The number of students in each team is ",students_per_group, " and left out is ",left_out)