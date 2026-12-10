# def square(x):
#     """
#     this function takes a number as input and return its square
#     """
#     return x**2
# x = int(input("enter the number:-"))
# output = square(x)
# print(f"the square of {x} is {output}")
# print("_"*70)

# # practice 1
# def greeting(name):
#     """
#     this function takes name as a input and return a greeting message "
#     """
#     return f"hello! {name }, welcome to python programming "

# name = input("enter your name:- ")
# greeting_message = greeting(name)
# print(greeting_message)

# # practice 2
# def calculate_operations(a,b, operations):
#     if operations == "+":
#         return a + b
#     elif operations == "-":
#         return a - b
#     elif operations == "*":
#         return a * b
#     elif operations == "/":
#         return a/b
   
# a = int(input("enter the first number :-"))
# b = int(input("enter the second number :-"))
# operations = input("enter the operations you want to perform(+,-,*,/):-")   
# print(calculate_operations(a,b,operations)) 
    
# # practice 3
# def avg_of_sub(english, gujrati, math,science, social_science):
#     total_marks = english +gujrati +math +science+social_science
#     avg = total_marks/5
#     return avg
# english = int(input("enter the marks of english:-"))
# gujrati = int(input("enter the marks of gujrati:-"))
# math = int(input("enter the marks of math:-"))
# science = int(input("enter the marks of science:-"))
# social_science = int(input("enter the marks of social science:-"))
# avg = avg_of_sub(english,gujrati,math,science,social_science)
# print(avg)

# # lambda functions
# square = lambda n : n*n
# print(square(55))

# maximum = lambda a,b : a if a > b else b
# print(maximum(10,25))

# minimum = lambda a,b : a if a < b else b
# print(minimum(10,25))

# check = lambda n : "even" if n % 2 == 0 else "odd"
# n = int(input("enter the number:-"))
# print(check(n))


# file handling 
# read,file
# from os import read

file = open("chetna.txt","r")
content = file.read()
print(content)
print("_"*70)

file2 = open("my_data.txt","r")
content2 = file2.read()
print(content2)

file2 = open("my_data.txt","w")
file2.write("hello world!")
file2.close()
file2 = open("my_data.txt","r")

file3 = open("student.txt","w")
file3.write("my name is xyz")
file3.close()
file3 = open("student.txt","r")
print(file3.read())
file3.close()

file3= open("student.txt","w")
file3.write("1. My name is Chaitna.\n 2. I am learning Python\n3. I want to become a Data Scientist.\n4. I am learning File Handling.")
file3.close()
file3 = open("student.txt","r")
print(file3.read())
file3 = open("student.txt","a")
file3.write("\n 5. i am learning python to become a data scientist.")
file3 = open("student.txt","r")
print(file3.read())
print(file3.tell())
print(file3.seek(10))
print(file3.read())
print(file3.readlines())
print(file3.readline(200))


with open("student.txt","w") as f:
    f.write("hello python")   


# exception handling
try:
  a = int(input("enter number:- "))
  b = int(input("enter number:-"))
  print(a/b)
except:
    print("error occured!")
else:
    print("calculation done successfully!")

finally:
    print("program completed.")





# try:
#     file = open("student.txt","r")
#     content = file.read()
#     print(content)
# except FileNotFoundError:
#     print("File not found!")
# except PermissionError:
#     print("Permission denied!")
# finally:
#     file.close()

