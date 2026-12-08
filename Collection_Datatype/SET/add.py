# set1={1,2,3,4,5,6,7}
# set1.add(8)
# print(set1)
# set1.update([40,50,60])
# print(set1)


# s={1,2,3,4}
# s2={5,6,7,8}
# s.update(s2)
# print(s)
# # this combined 2 set {1, 2, 3, 4, 5, 6, 7, 8}

# remove method in SET

# set1 = {1,2,3,4,5,6,7}
# set1.remove(3)
# print(set1)
# {1, 2, 4, 5, 6, 7}
# the remove methid is used to delete a specific element

# set1.remove(20)
# print(set1) # shows keyerror : 20

# set1.discard(4) # error not show if not present 
# print(set1)

# pop () METHOD
# data = set1.pop()
# print("which element removed : ", data)
# print(set1)

# clear() METHOD
# set1.clear()
# print(set1)
# # op- set()

# copy() METHOD shallow copy

# s1={1,2,3}
# s2 = s1.copy()
# print(s2)    # {1, 2, 3}
# s2.add(40)   
# print(s1)    # {1, 2, 3}
# print(s2)    # {40, 1, 2, 3}


# SET MATHEMATICAL OPERATION
# UNION - unique element 
# INTERSECTION - common elements
# difference 


a = {1,2,3,4,5,6,7,8}
b = {4,5,6,7,8,9,10}
# data = a.union(b)
# print(data)
# print(a | b) # union operator se

# data = a.intersection(b) 
# print("INTERSECTON =",data)
# print("And operator:" , a & b) # and operator se
# # op - INTERSECTON = {4, 5, 6, 7, 8}

# print(a.difference(b))
# {1, 2, 3}

# reverse difference AISA BHI KR SAKTE HAI
# print(a-b)  # {1, 2, 3}
# print(b-a)  # {9, 10}

# print(b.difference(a))
# {9, 10}

a = {1,2,3,4,5,6,7,8}
b = {4,5,6,7,8,9,10}

# symmetric difference
#it remove common elements

data =a.symmetric_difference(b)
print(data)
# common ko delete kr dega baki print
# {1, 2, 3, 9, 10}
print(a ^ b)    # operator se 
# {1, 2, 3, 9, 10}
# 