# # # q1
# for i in range(1 ,11):
#     print(i)
# print("_"*60)


# # # q2
# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i)
# print("_"*60)  

# # # q3
# for i in range(1,21):
#     if i % 2 != 0:
#         print(i)
# print("_"*60) 

# # # q4
# for i in range(1,11):
#     print("5", "x", i, "=", 5*i )
# print("_"*70)

# # # q5
# num = int(input("enter the number:-"))
# total = 0
# for i in range(1, num+1):
#     print(i)
#     total = total + i
# print(total)

# # #day 6 q1
# count_even = 0 
# count_odd = 0
# for i in range(1,11):
#     num = int(input("enter number:-"))
#     if num % 2 == 0:
#        count_even = count_even + 1 
#     else :
#        count_odd = count_odd + 1  

#     print(f"odd number is :-",count_odd)
#     print(f"even number is :-", count_even)

## q2
# largest_num = int(input("enter number:-"))
# for i in range(2,5):
#     num = int(input("enter the number:-"))
#     if num > largest_num:
#      largest_num = num
# print("largest number is:- ",largest_num)

# # # q3
# total = 0
# for i in range(1,11):
#     num = int(input("enter the number:-"))
#     if num % 2 == 0:
#      total = total + num
# print("total is:-", total)
    

# # # # dsa arrays 
# # # q1
# exp = [2200,2350,2600,2130,2190]
# print(exp[1] - exp[0])
# print(sum(exp[:3]))
# if 2000 in exp:
#     print("true")
# else:
#     print("false")  
# exp.append(1980) 
# print(exp) 
# exp[3] = exp[3] - 200
# print(exp[3])
# print(exp)

# # # q 2
# heros = ['spider man', 'thor', 'hulk', 'iron man', 'captain america']
# print(len(heros))
# heros.append("black panther")
# print(heros)
# heros.remove("black panther")
# print(heros)
# heros.insert(3,"black panther") 
# print(heros)
# heros[1:3] = ["doctor stranger"]
# print(heros)
# heros = sorted(heros)
# print(heros)

# # q3
odd_number = []
max_num = int(input("enter the number:-"))
for i in range(1, max_num):
  if i  % 2 != 0:
    odd_number.append(i)
print(odd_number)
