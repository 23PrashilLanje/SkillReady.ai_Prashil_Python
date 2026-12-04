 # DATE 4 DECEMBER 2026 
# set ek built data structure hai
# A SET IS UNORDERED,MUTABLE COLLECTION OF UNIQUE ELEMENTS
# IT NOT ALLOWS DUPLICATE VALUES AND SUPPORT 
# MATHS OPERATION SUCH AS - UNION , INTERSECTION , DIFFERENCE , SYMMETRIC DIFFERENCE

# HOW TO CREATE SET ? {} , SET()

s ={1,2,3,4,5}
print(s)
s = set([10,20,30,3,4,5,6])
print(s)

# HOW TO CREATE EMPTY SET
# using set constructor

# set1 ={}
# print(type(set1))  # type 'dict'

# set2=set()
# print(set2)  # set()
# print(type(set2)) # <class 'set'>


# is it indexing slicing in set ?
# not support indexing and slicing in set

set3 = {1,2,3,4,5}
# print(set3)

for i in set3:
    print(i)