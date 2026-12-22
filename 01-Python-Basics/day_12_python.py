# # # q1
# attendance = []
# present = 0
# absent = 0
# for i in range(1,11):
#     atten = input("enter attendence present/absent:-")
#     attendance.append(atten)
#     if atten == "present ":
#         present = present +1
#     elif atten == "absent":
#         absent = absent + 1
#     else:
#         print("invalid input")    
# # toatl = present + absent
# persentage = (present/10) * 100
# print("total student :- " , present + absent)
# print("present :- ", present)
# print("absent :- ", absent)
# print("persentage is :-",persentage)           


# # # q2
# price = []
# expensive_list = []
# total = 0
# largest = 0
# for i in range(1,6):
#     pri = int(input("enter the price :-"))
#     price.append(pri)
#     total = total + pri
#     if pri > largest :
#        largest = pri
#     if pri > 500 :
#      expensive_list.append(pri) 

# avg = total / 5
# print(avg)
# print("total is :-", total)
# print("avg is :-", avg)
# print("expensive item is :- ", expensive_list)
# print("largest price is :-", largest)

# # q3
expense = []
high_exp = []
total = 0
lowest = 200000000000
monthly_income = 15000
for i in range(1,6):
    exp = int(input("enter the expense:-"))
    expense.append(exp)
    total = total + exp
    if exp < lowest:
        lowest= exp
    remaining_balance = monthly_income - total
    if exp > 2000:
        high_exp.append(exp)     
print("toatl is :-", total)
print("remaining balance is :-", remaining_balance)
print("high exp is :-", high_exp)
print("lowest exp is :-", lowest)        