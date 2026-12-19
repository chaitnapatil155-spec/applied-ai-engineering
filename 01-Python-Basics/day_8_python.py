# # day 8
# # q 1
# evencount = 0
# oddcount = 0
# for i in range(1,11):
#     num = int(input("enter the number:-"))
#     if num % 2 == 0:
#         evencount = evencount + 1
#     else:
#         oddcount = oddcount + 1
# print(evencount)
# print(oddcount)            

# # q2
# sumeven = 0
# sumodd = 0
# for i in range(1,6):
#     num = int(input("enter the number:-"))
#     if num % 2 == 0:
#         sumeven = sumeven + num
#     else:
#         sumodd = sumodd + num
# print(sumeven)
# print(sumodd)   

# # q3
# # find largest number
# max_even = None
# for i in range(1,11):
#     num = int(input("enter the number:-"))
#     if num % 2 == 0:
#        if max_even == None:
#         max_even = num
#        elif num > max_even:
#         max_even = num
# print(max_even)
        

# dsa linked list
# traversing in linked list
class node:
    def __init__(self,data):
        self.data = data 
        self.next = None
# creating nodes
node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)
# connecting nodes to form a linked list
node1.next = node2
node2.next = node3
node3.next = node4
# printing the  liked list
head = node1
current = head
while current is not None :
    print(current.data , end="->")
    current = current.next
print("none")    

print("_"*60)


# adding node at the beginning
head = node1
new_node= node(50)
new_node.next = head
head = new_node

current = head
while current is not None:
    print(current.data, end="->")
    current = current.next
print("None")   

print("-"*60)

# deleting the node from the end
current = head
while current.next.next is not None:
    current = current.next
current.next = None    
current = head
while current is not None :
    print(current.data , end="->")
    current = current.next
print("none") 

print("-"*60)

# deleting the particular node
current = head
while current.next.data != 30:
    current = current.next
current.next = current.next.next 
current = head   
while current is not None:
    print(current.data, end="->")
    current = current.next
print("none")

# # # singly linked list
new_node = node(5)
new_node.next = head
head = new_node

current = head
while current is not None:
    print(current.data, end="->")
    current = current.next
print("none")    