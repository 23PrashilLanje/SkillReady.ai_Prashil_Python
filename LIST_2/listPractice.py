# date 30 november

# fruits = ["apple", "banana","mango"]
# print(fruits[1])

# a =[5,10,15]
# a[0] = 100 # 0 index pe 100 add kro
# print(a)


# list = [1,2,3,4,5]
# masterr indexing emans left to right traverse


# LEETCODE TWO SUM  problem

# input nums = [2,7,11,15] , target = 9
#output :[0,1]

# target = 9
# list = [2,7,11,15]
# for i in range(len(list)):
#     for j in range(i+1,len(list)):
#         if list[i] + list[j] == target:
#             print(i,j)  # 0 1





# num = [10,20,30,40,50,60]
# largest = 0
# secondlargest = 0
# for i in num:
#     if i > largest:


# QUE FIND LARGEST , SEC LARGEST , THIRD LARGEST

# list = [1,2,3,4,5]
# largest = list[0]
# secondlargest = 0
# thirdlargest = 0

# for i in list:
#     if i > largest:
#         largest = i
# for i in list:
#     if i < largest and i > secondlargest:
#         secondlargest = i
# for i in list:
#     if i < secondlargest and i > thirdlargest:
#         thirdlargest = i
# print("largest" , largest)
# print("secondlargest", secondlargest)        
# print("thirdlargest", thirdlargest)        



# QUE FIND LARGEST , SEC LARGEST , 
# sir code for THIS


# list = [1,4,3,2,5,7,8,6]
# largest = 0
# secondlargest = 0
# thirdlargest = 0 

# for i in list:
#     if i > largest:
#         secondlargest = largest
#         largest = i
  
# print(largest)
# print("second largest" , secondlargest)

###############################

# list = [10,20,30,40,50,60]
#find largest and second largest element in list with example


# numbers = [10, 20, 30, 40, 50, 60]

# largest = float('-inf')
# second_largest = float('-inf')

# for i in numbers:

#     if i > largest:
#         second_largest = largest
#         largest = i

#     elif i > second_largest and i != largest:
#         second_largest = i

# print("Largest:", largest)
# print("Second largest:", second_largest)
