
# Disjoint sets and isdisjoint()
# this method is used to check the common element
# there is no data print, only true or false

a = {1,2,3}
b = {4,5,6}
print(a.isdisjoint(b)) # True


a = {1,2,3}
b = {4,5,3}
print(a.isdisjoint(b)) # False

