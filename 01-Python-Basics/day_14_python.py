# salary_list = []
# high_salary = []
# low_salary = []
# total = 0
# highhest_salry = 0
# lowest_salary = 100000000000
# count = 0
# for i in range(1,9):
#     salr = int(input("enter the salary :-"))
#     salary_list.append(salr)
#     total = total + salr
#     if salr > 30000:
#         high_salary.append(salr)
#         count = count + 1
#     if salr > highhest_salry:
#             highhest_salry = salr
#     if salr < 15000:
#         low_salary.append(salr)
#     if salr < lowest_salary:
#             lowest_salary = salr
# avg = total / 8           
# print("total salary is :-", total)
# print("avg is :-", avg)
# print("high salary is :-", high_salary)
# print("low salary is :-", low_salary)
# print("highest salary is :-", highhest_salry)
# print("lowest salry is :-", lowest_salary)
# print("high salary count :-", count)


# # # q2
# transaction = []
# total_deposite = 0
# total_withdraw = 0
# deposite_count = 0
# withdraw_count = 0
# starting_balance = 10000
# for i in range(1,11):
#     tran = int(input("enter the transacction amount:-"))
#     transaction.append(tran)
#     if tran > 0 :
#         total_deposite = total_deposite + tran
#         deposite_count = deposite_count + 1
#     else:
#         total_withdraw = total_withdraw + abs(tran)
#         withdraw_count = withdraw_count + 1

# final_balance = starting_balance + total_deposite - total_withdraw   
# print("total deposited :-", total_deposite )
# print("total withdraw :-", total_withdraw)
# print("deposit count :-", deposite_count)
# print("withdrawal count :-", withdraw_count)
# print("final balance is :-", final_balance)    


# # q3
orders = []
total_sales = 0
high_orders = []
low_orders = []
highest_order = 0
highest_count = 0
lowest_order = 10000000000000
for i in range(1,11):
    ord = int(input("enter the order amount :"))
    orders.append(ord)
    total_sales = total_sales + ord
    if ord > 2000:
        high_orders.append(ord)
        highest_count = highest_count + 1
    if ord > highest_order:
        highest_order = ord
    if ord < lowest_order:
        lowest_order = ord        
    if ord < 500:
        low_orders.append(ord)
avg = total_sales / 10        
print("total sales :", total_sales)
print("avg order :", avg)
print("high order:", high_orders)
print("low order :", low_orders)
print("highest order :", highest_order)
print("lowest order :", lowest_order)     
print("high order count :", highest_count)   
