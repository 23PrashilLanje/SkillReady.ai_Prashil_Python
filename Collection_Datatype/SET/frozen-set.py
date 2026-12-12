# frozen set is a immutable set cannot changed the value
# 

fixed = frozenset([1,2,2,3])
print(fixed)  # frozenset({1, 2, 3})
print(fixed  | {4})  # frozenset({1, 2, 3, 4})


a = frozenset([10,20,30,40,50])
print(a)

# convert list anad tuple intp frozenset

number = [1,2,3,4,5,6]
data = frozenset(number)
print(data) # frozenset({1, 2, 3, 4, 5, 6})
