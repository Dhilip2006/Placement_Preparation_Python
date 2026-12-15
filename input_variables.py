num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
sum = num1 + num2
print("The sum of", num1, "and", num2, "is:", sum)
print("Address of num1:", id(num1))
print("Address of num2:", id(num2))
print(num1 is num2)
print(num1 is not num2)