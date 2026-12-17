# THIS IS UPDATED ON 3 DECEMBER LIST PRACTICE FROM CHATGPT 
# ALL METHODS AND FUNCTION OF LIST

numbers = [10, 20, 30, 40, 50, 20, 30]
# A - adding elements

# 1. append() Add one element at the end
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.append(60)
# print(numbers)
# # op [10, 20, 30, 40, 50, 20, 30, 60]


# 2. extend() – Add multiple elements
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.extend([70,80])
# print(numbers)
# # op [10, 20, 30, 40, 50, 20, 30, 70, 80]


# 3. insert() – Add an element at a particular position
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.insert(2,100)
# print(numbers)
# # op -[10, 20, 100, 30, 40, 50, 20, 30]

# B removing elements

# 4. remove() – Remove a particular value
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.remove(20)
# print(numbers)
# # op- [10, 30, 40, 50, 20, 30]


# 5. pop() – Remove an element using its index
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.pop(2)
# print(numbers)
# # op- [10, 20, 40, 50, 20, 30]


# 6. clear() – Remove all elements
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.clear()
# print(numbers)
# # op - []

# C. Searching and counting
# 7. index() – Find the position of an element
# numbers = [10, 20, 30, 40, 50, 20, 30]
# print(numbers.index(30))
# # 2 / Why 2? Because the first occurrence of 30 is at index 2.


# 8. count() – Count how many times a value occurs
# numbers = [10, 20, 30, 40, 50, 20, 30]
# print(numbers.count(20))
# # op- 2


# D. Sorting and reversing

# 9. sort() – Arrange elements in ascending order
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.sort()
# print(numbers)

# # For descending order:
# numbers.sort(reverse=True)
# print(numbers)

# 10. reverse() – Reverse the current order
# numbers = [10, 20, 30, 40, 50, 20, 30]
# numbers.reverse()
# print(numbers)
# # op- [30, 20, 50, 40, 30, 20, 10]


# 11. copy() – Create a separate copy of the list
# numbers = [10, 20, 30, 40, 50, 20, 30]
# new_numbers = numbers.copy()
# new_numbers.append(100)

# print(numbers)
# print(new_numbers)


# 3. Important Python built-in functions used with lists


# numbers = [10, 20, 30, 40, 50, 20, 30]

# print(len(numbers))        # 7 count how many
# print(min(numbers))        # 10 min number
# print(max(numbers))        # 50 max number
# print(sum(numbers))        # 200 addition 
# print(sorted(numbers))     # [10, 20, 20, 30, 30, 40, 50]
# print(any(numbers))        # True
# print(all(numbers))        # True




# numbers = [30, 10, 50, 20]
# result = sorted(numbers)
# print(result)  # [10, 20, 30, 50]
# print(numbers) # [30, 10, 50, 20]
# print(30 not in numbers)

# 4. Other important list operations

# # 1. Membership – in and not in
# numbers = [10,20,30,40,50,20,30]
# print(30 in numbers)  # True
# print(100 not in numbers) # True

# # 2. Slicing – Get a portion of a list
# numbers = [10,20,30,40,50,20,30]
# print(numbers[1:4]) # [20, 30, 40]
# print(numbers[:3])  # [10, 20, 30]
# print(numbers[2:])  # [30, 40, 50, 20, 30]
# print(numbers[:: -1]) # [30, 20, 50, 40, 30, 20, 10] reverse list


# # 3. Concatenation – Join two lists
# a = [10, 20, 30]
# b = [40, 50, 60]
# c = a + b
# print(c) #[10, 20, 30, 40, 50, 60]

# # 4. Repetition – Repeat a list
# numbers = [10, 20]
# print(numbers * 3)
# # [10, 20, 10, 20, 10, 20]

# 5. enumerate() – Get both index and value
# numbers = [10,20,30,40]
# for index,value in enumerate(numbers):
#     print(index,value)
# 0 10
# 1 20
# 2 30
# 3 40


# # LIST PRACTICE GPT TASK 1 - BASIC OPERATION # #

# numbers = [10,20,30,40,50]
# numbers.append(60)
# print(numbers)

# numbers.extend([70,80])
# print(numbers)

# numbers.insert(2,100)
# print(numbers)

# numbers.remove(30)
# print(numbers)

# # LIST PRACTICE GPT TASK 2 - BASIC OPERATION # #

numbers = [10, 20, 30, 20, 40, 20, 50, 30]

# 1. Find length of list
# 2. Count how many times 20 appears
# 3. Find first index of 30
# 4. Check whether 100 exists
# 5. Find largest and smallest numbers
# 6. Calculate total sum

# print(len(numbers)) # 8
# print(numbers.count(20)) # 3
# print(numbers.index(30)) # 2
# print(100 in numbers)  # False

# largest = max(numbers)
# smallest = min(numbers)
# print(largest)  # 50
# print(smallest)  # 10

# total = sum(numbers)
# print("Total" , total)

# Find largest and smallest using a loop:

# numbers = [10, 20, 30, 20, 40, 20, 50, 30]

# largest = numbers[0]
# smallest = numbers[0]

# for i in numbers:

#     if i > largest:
#         largest = i

#     if i < smallest:
#         smallest = i

# print("largest :", largest)
# print("smallest :", smallest)

# Calculate sum using a loop:

# numbers = [10, 20, 30, 20, 40, 20, 50, 30]

# total = 0
# for i in numbers:
#     total += i
#     # total = total + i

# print("Total: ",total)


#Find the largest and smallest numbers.
# a = [15, 45, 12, 89, 23]
# print(min(a))  # 12
# print(max(a))  # 89

# smallest = a[0]
# largest = a[0]

# for i in a:
#     if i > largest:
#         largest = i

#     if i < smallest:
#         smallest = i

# print("largest:" , largest)
# print("smallest:", smallest)


#Question 2. Find the total sum.
# b = [10, 20, 30, 40]
# sum = 0

# for i in b:
#     sum += i
# print("sum:", sum)










