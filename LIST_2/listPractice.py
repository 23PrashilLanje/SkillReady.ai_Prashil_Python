# date 30 november

# fruits = ["apple", "banana","mango"]
# print(fruits[0])

# a =[5,10,15]
# a[0] = 100 # 0 index pe 100 add kro
# print(a)


# list = [1,2,3,4,5]
# masterr indexing emans left to right traverse

# leetcode two sum problem

# input nums = [2,7,11,15] , target = 9
#output :[0,1]

target = 9
list = [2,7,11,15]
for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i] + list[j] == target:
            print(i,j)  # 0 1