item1 = float(input("Enter the price of the first item: "))
item2 = float(input("Enter the price of the second item: "))
discount_percent = int(input("Enter the discount percentage: "))

total_amt = item1 + item2
discounted = total_amt - (total_amt*(discount_percent/100))
saved = total_amt-discounted

print("Total Amount: ", total_amt)
print("Discounted Price: ",discounted)
print("Saved Amount: ",saved)