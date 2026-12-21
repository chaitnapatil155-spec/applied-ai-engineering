# numbers = []
# unique_list = []
# for i in range(1,11):
#     num = int(input("enter the number:-"))
#     numbers.append(num)
#     for num in numbers:
#         if num not in unique_list:
#             unique_list.append(num)
# print(numbers)
# print(unique_list)   

# # # q2
# even_num = []
# odd_num = []
# for i in range(1,6):
#    num = int(input("enter the number:-"))
#    if num % 2 == 0:
#        even_num.append(num)
#    else :
#        odd_num.append(num) 
# print(even_num)
# print(odd_num)         

# # q3
common_list = []
list1 = []
list2 = []
for i in range(1,6):
  num = int(input("enter the number:-"))
  list1.append(num)
for i in range(1,6):
  num = int(input("enter tne number:-"))
  list2.append(num)  
for num in list1:
  if num in list2:
   if num not in  common_list:
    common_list.append(num)
print(common_list)     

  
  