#  # q1
# name = input("enter your name:- ")
# age =  int(input("enter your age:-"))
# print(f"my name is {name}.")
# print(f"my age is {age}.")
# # q2
# num1 = int(input("enter 1st number:-"))
# num2 = int(input("enter 2nd number:-"))
# print(f"addition is:- { num1 + num2}")
# print(f"subtraction is:- {num1 - num2}")
# print(f"multiplication is:- {num1 * num2}")
# # q3
# num = int(input("enter the number:- "))
# if num % 2 == 0:
#     print("even")
# else:
#     print("odd")    
# # # q5
# num1 = int(input("enter 1 number:-"))
# num2 = int(input("enter 2 number"))
# num3 = int(input("enter 3 number"))
# if num1 > num2 and num1 >num3:
#         print(num1)
# elif num2 >num1 and num2 > num3:
#         print(num2)
# else:
#         print(num3)
# # day 2 q 1
# name = input("enter your name:- ")
# math = int(input("enter 1 sub marks:-"))
# english = int(input("enter 2 sub marks:- "))
# python = int(input("enter 3 sub marks:- "))
# print(f"name: {name}")
# print(f"maths: {math}")
# print(f"english: {english}")
# print(f"python:{python}")
# total_marks = math + english + python 
# print(f"total_marks: {total_marks}")
# avg = total_marks/3
# print(f"avg: {avg}")

# # q2
# marks = int(input("enter ypur marks:-"))
# if marks >= 35:
#     print("pass")
# else:
#     print("fail")    

# ## q 3
# num = int(input("enter the number:-"))
# if num > 0 :
#     print("positive")
# elif num < 0:
#     print("negitive")
# else :
#     print("zero")        

# ## q 4
# num1 = int(input("enter 1 number:-"))
# num2 = int(input("enter 2 number:-"))
# if num1 > num2:
#     print("first number is largest")
# elif num2 > num1 :
#     print("second number is largest")
# else:
#     print("both are equal")        

# ### q 5
# num = int(input("enter number:-"))
# if num % 2 == 0 :
#     print("even") 
# if num  % 2 != 0:
#     print("odd") 
# if num > 0:
#     print("poditive")
# if num < 0:
#     print("negitive")
# elif num == 0:
#     print("zero")               

# # day 3 q1
# num1 = int(input("enter 1 number:-"))
# num2 = int(input("enter 2 number:-"))
# choice = input("enter operations (+,-,*,/) :-")
# if choice == "+":
#     print(f"addition is :- {num1 + num2}")
# elif choice == "-" :
#     print(f"substraction is :- {num1 - num2}")
# elif choice == "*":
#     print(f"multiplication is :- {num1 * num2}") 
# elif choice == "/":
#     print(f"division is :- {num1 % num2}")
# else:
#     print("invalid operations")             

# # # q 2
# age = int(input("enter your age:-"))
# if age >= 0 and age <= 12:
#     print("child")
# elif age >= 13 and age <= 19:
#     print("teenager")
# elif age >= 20 and age <= 59:
#     print("adult")
# elif age >= 60 :
#     print("senior citizen") 
# elif age < 0:
#     print("invalid age")              

# # q 3
# num = int(input("enter number:-"))
# if num % 5 == 0  and num % 3 == 0:
#     print("divide by both")
# elif num % 5 == 0:
#     print("divide by 5")
# elif num % 3 == 0:
#     print("divide by 3") 
# else:
#     print("not divide by 3 or 5")           

# #q4
# num1 = int(input("enter 1 number:-"))
# num2 = int(input("enter 2 number:-"))
# num3 = int(input("enter 3 number:-"))
# if num1 == num2 == num3 :
#     print("all are equal")
# elif num1 == num2 :
#     print("two num are equal") 
# elif num2 == num3:
#     print("two num are equal")
# elif num1 == num3:
#     print("two num are equal")    
# else:
#     print("all are different")    

# # q 5
unit = int(input("enter biils unit:-"))
if unit < 0:
    print("invalid units")
elif unit >= 0 and unit <= 100:
    print(f"toyal bill amount is :- {unit*5}")
elif unit >= 101 and unit <= 200:
    print(f"total bill amount is = {unit*7}") 
else:
    print(F"total bill amount is :- {unit*10}")       
