# CHATGPT 

# Next: List logic practice – Level 1

# numbers = [10, 20, 30, 40, 50, 20, 30, 60]

# #1 	Print all elements using a loop	All elements

# for i in numbers:
#     print(i) 


# Task 2 – Print only even numbers
numbers = [10, 20, 30, 40, 50, 20, 30, 60]

# for i in numbers:
#     if i % 2 == 0:
#         print("even :", i)

# # Task 3 – Print only odd numbers
# for i in numbers:
#     if i % 2 != 0:
#         print("No odd numbers found :", i)


# numbers = [10, 20, 30, 40, 50, 20, 30, 60]

# found = False

# for i in numbers:
#     if i % 2 != 0:
#         print("Odd:", i)
#         found = True

# if found == False:
#     print("No odd numbers found")


# Task 4: Count how many even numbers and odd numbers are present.

# numbers = [10, 15, 20, 25, 30, 35]

# even = 0
# odd = 0

# for i in numbers:
#     if i % 2 == 0:
#         even = even + 1

#     if i % 2 != 0:
#         odd = odd + 1

# print("even" , even)
# print("odd", odd)
# print(even + odd)

# next task same as above

numbers = [12, 17, 22, 31, 44, 51, 60, 73]

# 1. Count even numbers
# 2. Count odd numbers
# 3. Print both counts

even = 0
odd = 0

for i in numbers:
    if i % 2 == 0:
        even = even + 1

    if i % 2 != 0:
        odd = odd + 1

print("even count" , even)
print("odd count" , odd)
print(even + odd)