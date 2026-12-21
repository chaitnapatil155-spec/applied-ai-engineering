# # q1
# numbers = []
# checked = []
# for i in range(1,7):
#   num = int(input("enter the number:-"))
#   numbers.append(num)
# for num in numbers:
#     if num not in checked:
#      count = 0
#      for x in numbers:
#       if x == num:
#         count  = count + 1
#      print(num,"appears", count,"times")
#      checked.append(num)
        

# # # q2
# # q1
# numbers = []
# checked = []
# largest = 0
# second_largest = 0
# for i in range(1,6):
#   num = int(input("enter the number:-"))
#   numbers.append(num)
# for num in numbers:
#     if num not in checked:
#      count = 0
#      for x in numbers:
#       if x == num:
#         count  = count + 1
#         if count> largest:
#           second_largest = largest
#           largest = count        
#         elif count < largest and count > second_largest:
#           second_largest = count
#      print(num,"appears", count,"times")
#      checked.append(num)
# print(second_largest)
        

# # # q3
# expenses = []
# more_exp = []
# total = 0
# for i in range(1,6):
#     exp = int(input("enter the expense:-"))
#     expenses.append(exp)
#     total = total + exp
#     if exp > 500:
#         more_exp.append(exp)
# avg = total / 5
# print("avg of expenses:-" ,avg)
# remaining_amount = 5000 - total
# print("remaining amount is :- " ,remaining_amount)
# print("more_ expenses:-", more_exp)

    
# # q4
# daily sales tracker
sales = []
high_sales = []
low_sales = []
total = 0
largest = 0
for i in range(1,6):
    sal = int(input("enter the sales amount:-"))
    sales.append(sal)
    total = total + sal
    if sal > 1000:
        high_sales.append(sal)
    if sal> largest:
            largest = sal
    elif sal <= 1000:
        low_sales.append(sal)   
    for i in high_sales:
      print(high_sales)   
avg = total / 5
print("toatl sales is:-", total)
print("avg of sales:-" ,avg)
print("high sales is:-" , high_sales)
print("lowest sales is:-", low_sales)
print("largest :-", largest)
