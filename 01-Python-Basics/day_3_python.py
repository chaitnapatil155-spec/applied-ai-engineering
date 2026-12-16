# # # class and objects
# # class faculty:
# #     def putdata(self):
# #         self.id = int(input("enter your id:-"))
# #         self.name = input("enter your name:-")
# #         self.salary = float(input("enter your salary:-"))
# #     def display(self):
# #         print("employee id:-", self.id)
# #         print("employee name:- ", self.name)
# #         print("employee salary:-", self.salary)
# # a = faculty()
# # a.putdata()
# # a.display()          

# # class student:
# #     def __init__(self, roll_no, name, marks):
# #         self.roll_no = roll_no
# #         self.name = name
# #         self.marks = marks
# #     def putdata(self):
# #         self.roll_no = int(input("enter the roll no:-"))
# #         self.name = input("enter the name:-")
# #         n = int(input("enter thr number of subject:-"))
# #         marks =[]
# #         for i in range(n):
# #             n = int(input(f"enter subject {i+1} marks:- "))
# #             marks.append(n)
# #             self.marks = marks
# #     def avg(self):
# #         avg = sum(self.marks)/len(self.marks)  
# #         return avg
# #     def result(self):  
# #         if self.avg() > 40:
# #             print("pass")
# #         else:
# #             print("fail")
# #     def dispaly(self):
# #         print("roll_no of the student:-", self.roll_no)    
# #         print("name of the student:-", self.name) 
# #         print("avg of marks:-", self.avg())
# #         print("final result :-", self.result())


# # a = student(0,"",[])
# # a.putdata()
# # a.result()
# # a.dispaly()

# # ^^^^^^^ bank account management ^^^^^^^
# class bankaccount():
#     def __init__(self,holder_name,account_no,balance):
#         self.name = holder_name
#         self.account_no = account_no
#         self.balance = balance
#     def deposite(self):
#         amount = int(input("enter how many amount you want to deposite?  :-"))
#         print("deposite successfully!")
#         self.balance = self.balance+ amount
#     def withdraw(self):
#         self.withdraw_amount = int(input("enter how many amount you want to withdraw:-"))
#         if self.balance > self.withdraw_amount : 
#             self.balance = self.balance - self.withdraw_amount
#             print("withdraw succesfully!")
#         else:
#             print("insufficient balance") 
#     def check_balance(self) :
#         print(self.balance)
#         print("_"*70)
#     def menu(self):
#         while True:
#          print("1.deposite") 
#          print("2.withdraw")
#          print("3.check balance")
#          print("4.exit")
#          choice = int(input("enter your choice:- "))
#          if choice == 1:
#            self.deposite()
#          elif choice == 2:
#             self.withdraw()
#          elif choice == 3:
#             self.check_balance()
#             print("_"*70)
#          elif choice == 4:
#             print("thank you!")       
#          else:
#             print("invalid choice")       
#             print("_"*60)

# customer = bankaccount("",0,1000)
# customer.menu()


# student = []
# for i in range (5):
#     name = input(f"enter {i} student name:-  ")
#     student.append(name)
# print(student)       

# # q1
# name = input("enter your name:- ")
# age =  int(input("enter your age:-"))
# print(f"my name is {name}.")
# print(f"my age is {age}.")
## q2
# num1 = int(input("enter 1st number:-"))
# num2 = int(input("enter 2nd number:-"))
# print(f"addition is:- { num1 + num2}")
# print(f"subtraction is:- {num1 - num2}")
# print(f"multiplication is:- {num1 * num2}")
## q3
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

## q2
# marks = int(input("enter ypur marks:-"))
# if marks >= 35:
#     print("pass")
# else:
#     print("fail")    

### q 3
# num = int(input("enter the number:-"))
# if num > 0 :
#     print("positive")
# elif num < 0:
#     print("negitive")
# else :
#     print("zero")        

### q 4
# num1 = int(input("enter 1 number:-"))
# num2 = int(input("enter 2 number:-"))
# if num1 > num2:
#     print("first number is largest")
# elif num2 > num1 :
#     print("second number is largest")
# else:
#     print("both are equal")        

### q 5
num = int(input("enter number:-"))
if num % 2 == 0 :
    print("even")
if num % 2 != 0:
    print("odd") 
if num > 0:
    print("poditive")
if num < 0:
    print("negitive")
elif num == 0:
    print("zero")               