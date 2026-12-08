# date 8 december 
# in- place set operations
# duplicate element removes here
# add element combined 
# ex -or equals combined same as union

# same as union

a = {1,2,3}
a |= {4,5}
print(a)  # {1, 2, 3, 4, 5}

# same like intersection
a &={4,5,6}
print(a)   # {4, 5}

# same differencee
a -={2,3,4}
print(a) # {5}

# same as symmetric difference
a ^={1,2,3,4,5}
print(a) # {1, 2, 3, 4}
