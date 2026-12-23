# # # q1
# marks = []
# total = 0
# pass_student = 0
# fail_student = 0
# largest = 0
# smallest = 10000
# for i in range(1,11):
#     mark = int(input("enter the marks:-"))
#     marks.append(mark)
#     if mark >= 35 :
#      pass_student = pass_student + 1
#     else:
#      fail_student = fail_student + 1
#     if mark > largest :
#         largest = mark
#     elif mark < smallest:
#         smallest = mark
#     total = total + mark    
# print(total)
# avg = total / 10
# print(avg)        
# print("total marks is :-", total)
# print("avg is :-", avg)
# print("pas student is :-",pass_student)
# print("fail student is:-", fail_student)
# print("largest marks is :-", largest)
# print("smallest marks is :-", smallest)

# # # q2
# stock_list = []
# low_stock = []
# high_stock = []
# count = 0
# total = 0
# largest_stock = 0
# for i in range(1,9):
#     stock = int(input("enter the stock:-"))
#     stock_list.append(stock)
#     total = total + stock
#     if stock < 10:
#         low_stock.append(stock)
#         count = count + 1
#     elif stock > 50:
#         high_stock.append(stock)
#     if stock > largest_stock:
#             largest_stock = stock
# print("toatl score is :-", total)
# print("low stock is :-", low_stock)
# print("high stock is :-", high_stock)
# print("highest stock ", largest_stock)
# print("low stock product count is :-", count)

# # q3
withdrawals = []
total = 0
largest_withdraw = []
small_withdraw = []
max_withdraw = 0
min_withdraw = 10000
count = 0
for i in range(1,9):
    amount = int(input("enter the withdrawal amount:-"))
    withdrawals.append(amount)
    total = total + amount
    if amount > 1000:
        largest_withdraw.append(amount)
        count = count + 1
    elif amount <= 500:
        small_withdraw.append(amount)
    if amount > max_withdraw:
        max_withdraw = amount 
    if amount < min_withdraw:
        min_withdraw = amount 
print("toatl withdraw is :-", total)
print("large withdraw is :-", largest_withdraw)
print("small withdraw is :-", small_withdraw)
print("large withdraw count is :-", count)
print("highest withdraw :-", max_withdraw)
print("lowest withdraw :-", min_withdraw)       
        
