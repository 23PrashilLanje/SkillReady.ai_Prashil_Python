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


numbers = [10, 20, 30, 40, 50, 20, 30, 60]

found = False

for i in numbers:
    if i % 2 != 0:
        print("Odd:", i)
        found = True

if found == False:
    print("No odd numbers found")