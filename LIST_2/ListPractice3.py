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

# numbers = [12, 17, 22, 31, 44, 51, 60, 73]

# # 1. Count even numbers
# # 2. Count odd numbers
# # 3. Print both counts

# even = 0
# odd = 0

# for i in numbers:
#     if i % 2 == 0:
#         even = even + 1

#     if i % 2 != 0:
#         odd = odd + 1

# print("even count" , even) # 4
# print("odd count" , odd)   # 4
# print(even + odd)   # 8



# Next challenge – Task 5: Find duplicate elements

# numbers = [10, 20, 30, 20, 40, 50, 30, 60]

# for i in range(len(numbers)):
#     for j in range(i + 1 , len(numbers)):
#     # for j in range(0, len(numbers)):
#         if numbers[i] == numbers[j]:
#             print("Duplicate:",numbers[i])
#             break



# another exampe for findout duplicate

# numbers = [10,20,20,20]

# for i in range(len(numbers)):
#     for j in range(i + 1 , len(numbers)):
#         if numbers[i] == numbers[j]:
#             print("Duplicate :" , numbers[i])
#             # without break output is this
#             # Duplicate : 20
#             # Duplicate : 20
#             # Duplicate : 20
#             break


# another example
# numbers = [10, 20, 20, 20, 40, 50, 30, 30]

# for i in range(len(numbers)):
#     for j in range(i + 1, len(numbers)):
#         if numbers[i] == numbers[j]:
#             print("Duplicate:" , numbers[i])
#             break
#         # Duplicate: 20
#         # Duplicate: 20
#         # Duplicate: 30

 # but we want to print the duplicate only one time

numbers = [10, 20, 20, 20, 40, 50, 30, 30]

already_print = False

for i in range(len(numbers)):
    for j in range(i + 1 , len(numbers)):
        if numbers[i] == numbers[j]:
            if already_print != numbers[i]:
                print("Duplicate:" , numbers[i])
                already_print = numbers[i]
                break
            # Duplicate: 20
            # Duplicate: 30

### ex

numbers = [5, 5, 10, 10, 15, 15]

last_duplicate = None

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j]:
            if last_duplicate != numbers[i]:
                print(numbers[i])
                last_duplicate = numbers[i]
            break