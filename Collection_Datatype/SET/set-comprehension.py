# duplicate element are automatically collapsed 


num =[1,2,3,4,5,6]
# for i in num:
#     if i % 2 == 0:
#         print("even",i)
#     else:
#         print("odd",i)


square = {n * n for n in num}
print(square) # {1, 4, 36, 9, 16, 25}
even = {i for i in num if i % 2 ==0}
print(even)  # {2, 4, 6}

