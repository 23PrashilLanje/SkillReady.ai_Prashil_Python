# frozen set is a immutable set cannot changed the value
# duplicate elements removed
# elements are unordered 
# elements cannot be modified

fixed = frozenset([1,2,2,3])
print(fixed)  # frozenset({1, 2, 3})
print(fixed  | {4})  # frozenset({1, 2, 3, 4})


a = frozenset([10,20,30,40,50])
print(a)

# convert list anad tuple intp frozenset
# this is unordered

number = [1,2,3,4,5,6]
data = frozenset(number)
print(data) # frozenset({1, 2, 3, 4, 5, 6})

tuple =(1,2,3,4,5)
data = frozenset(tuple)
print(data)   # frozenset({1, 2, 3, 4, 5})
