# # class and objects
# class faculty:
#     def putdata(self):
#         self.id = int(input("enter your id:-"))
#         self.name = input("enter your name:-")
#         self.salary = float(input("enter your salary:-"))
#     def display(self):
#         print("employee id:-", self.id) 
#         print("employee name:- ", self.name)
#         print("employee salary:-", self.salary)
# a = faculty()
# a.putdata()
# a.display()          

# class student:
#     def __init__(self, roll_no, name, marks):
#         self.roll_no = roll_no
#         self.name = name
#         self.marks = marks
#     def putdata(self):
#         self.roll_no = int(input("enter the roll no:-"))
#         self.name = input("enter the name:-")
#         n = int(input("enter thr number of subject:-"))
#         marks =[]
#         for i in range(n):
#             n = int(input(f"enter subject {i+1} marks:- "))
#             marks.append(n)
#             self.marks = marks
#     def avg(self):
#         avg = sum(self.marks)/len(self.marks)  
#         return avg
#     def result(self):  
#         if self.avg() > 40:
#             print("pass")
#         else:
#             print("fail")
#     def dispaly(self):
#         print("roll_no of the student:-", self.roll_no)    
#         print("name of the student:-", self.name) 
#         print("avg of marks:-", self.avg())
#         print("final result :-", self.result())


# a = student(0,"",[])
# a.putdata()
# a.result()
# a.dispaly()

# ^^^^^^^ bank account management ^^^^^^^
class bankaccount():
    def __init__(self,holder_name,account_no,balance):
        self.name = holder_name
        self.account_no = account_no
        self.balance = balance
    def deposite(self):
        amount = int(input("enter how many amount you want to deposite?  :-"))
        print("deposite successfully!")
        self.balance = self.balance+ amount
    def withdraw(self):
        self.withdraw_amount = int(input("enter how many amount you want to withdraw:-"))
        if self.balance > self.withdraw_amount : 
            self.balance = self.balance - self.withdraw_amount
            print("withdraw succesfully!")
        else:
            print("insufficient balance") 
    def check_balance(self) :
        print(self.balance)
    def menu(self):
        while True:
         print("1.deposite") 
         print("2.withdraw")
         print("3.check balance")
         print("4.exit")
         choice = int(input("enter your choice:- "))
         if choice == 1:
           self.deposite()
         elif choice == 2:
            self.withdraw()
         elif choice == 3:
            self.check_balance()
         elif choice == 4:
            print("thank you!")       
         else:
            print("invalid choice")       

customer = bankaccount("",0,1000)

customer.menu()
