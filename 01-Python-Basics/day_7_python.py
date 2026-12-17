smalleest_num = int(input("enter the number:-"))
for i in range(2,6):
    num = int(input("enter the number:-"))
    if smalleest_num > num :
         smalleest_num = num
print(smalleest_num)        

# q 2
postiviecount = 0
negitivecount = 0
zerocount = 0
for i in range(1,11):
    num = int(input("enter the numbre:-"))
    if num > 0 :
        postiviecount = postiviecount + 1
    elif num < 0:
        negitivecount = negitivecount + 1
    else:
        zerocount = zerocount + 1
print(postiviecount)
print(negitivecount)
print(zerocount)                 

# #q3
postivesum = 0
for i in range(1,11):
    num = int(input("enter the number:-"))
    if num > 0:
        postivesum = postivesum + num
print(postivesum)        


# # linked list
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
# printing the linked list
current = node1
while current is not None :
    print(current.data , end="->>>")
    current = current.next
print("none")    
