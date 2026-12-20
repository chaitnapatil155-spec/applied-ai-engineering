# ## q1 day 9 ^^^^^^^^^^^^^^
# num = int(input("enter the number:-"))
# smallest_num = num
# largest_num = num
# for i in range(2,11):
#     num = int(input("enter the number:- "))
#     if num > largest_num:
#         largest_num = num
#     if num < smallest_num:
#         smallest_num =  num
# print(largest_num)
# print(smallest_num)       


# # q 2
# count numbers greater than average
# sum = 0
# numbers = []
# large_nums = []
# for i in range(1,6):
#     num = int(input("enter the number:-"))
#     numbers.append(num)
#     sum = sum + num
# avg = sum /5
# for num in numbers:
#  if num > avg:
#     large_nums.append(num)
# print(avg)
# print(large_nums)

# # # q3
# numbers = []

# for i in range(1, 6):
#     num = int(input("Enter the number: "))
#     numbers.append(num)

# largest = numbers[0]
# second_largest = None

# for num in numbers[1:]:
#     if num > largest:
#         second_largest = largest
#         largest = num

#     elif num < largest and (second_largest is None or num > second_largest):
#         second_largest = num

# print("Second Largest:", second_largest)
# print("Largest:", largest)

# # dsa hasing map practise 
stock_price = {
    'march 6' : 310,
    'march 7' :340, 
    'march 8': 380,
    'march 9':302,
    'march 10': 297,
    'march 11':323
}
print(stock_price)
print(stock_price['march 11'])
print(stock_price['march 17'] = 7887)