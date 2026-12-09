# variables & strings
name = "chaitna"
print(name)
subject = "python programming"
print(subject)
print("_"*70)

# list , order is important, [],mutable, duplicates allowed
my_list = [1,2,3,4,5,6,7,8,9]
print(my_list)
my_list.append(10)
print(my_list)
print(my_list[0])
print(my_list[1])
print(my_list[2])
print(my_list[3])
print(my_list[4])
print(my_list[5])
print(my_list[6])
print("*"*20)
num = [10,20,30,40,50]
print(len(num))
print(num[1:4])
num.remove(30)
print(num)
print(len(num))

print("_"*80)

# tuples, order is important , (), immutable, duplicates allowed
coordinates = (10.07, 72.87, 33.33)
print(coordinates [0])
print(coordinates [1])
print(coordinates [2])
print("_"*70)

# setd, order is not important, {}, mutable, duplicates not allowed
my_set = {1,2,3,4,5,5,6,6,7,1,1,9,1,6,10}
print(my_set)
# Sets are unordered, so indexing doesn't work
# print(my_set [1])
print("*"*20)
set_1 = {1,2,3,4}
set_2 = {3,4,5,6}
print(set_1.union(set_2))
print(set_1.intersection(set_2))
print("_"*70)

# dictionaries, order is not important, {}, mutable , duplicates not allowed
my_dict = {"name": "chaitna", 
           "subject": "python programming",
           "marks":90
}
print(my_dict)
print("*"*20)
print(my_dict['name'])
print("*"*20)
print(my_dict['subject'])
print("*"*20)
print(my_dict['marks'])
print("*"*20)
print(my_dict.keys())
print(my_dict.values())
print("_"*70)



# ^^^^^^^^^^^^^^^if_else  and elif condition ^^^^^^^^^^
x = 10
if x > 0:
    print("x is positive")
else:
    print("x is negative")    

# accurancy = int(input("enter the accurancy of the model :- "))
# if accurancy >= 90:
#     print("model is ready for deploymeny")
# elif accurancy >= 75:
#     print("model needs some improvements")
# else:
#     print("model is not ready for deployment")

ai_model = ["gpt-4","gemini","Llama ", "claude"]
for i in ai_model:
    print("traning_model:" ,i)

for i in range(1,11):
    # print("chaitna")
    print(f"{i}. chaitna")

# For Loop with range()
for epoch in range(1, 6):  # 1 ते 5 पर्यंत चालेल
    print(f"Epoch {epoch}/5 completed")
print("_"*80)

# filtering number using loop + if
score = [55,67,90,88,78,12,98,95]
high_score = []
for s in score:
    if s >= 80:
        high_score.append(s)
print(f"high_score", high_score)     

fast_high_scores = [ s for s in score if s >= 80]
print(fast_high_scores)