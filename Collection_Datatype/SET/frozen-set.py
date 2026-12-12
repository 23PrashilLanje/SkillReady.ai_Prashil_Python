# frozen set is a immutable set cannot changed the value
# 

fixed = frozenset([1,2,2,3])
print(fixed)  # frozenset({1, 2, 3})
print(fixed  | {4})  # frozenset({1, 2, 3, 4})

a = frozenset([10,20,30,40,50])
print(a)


