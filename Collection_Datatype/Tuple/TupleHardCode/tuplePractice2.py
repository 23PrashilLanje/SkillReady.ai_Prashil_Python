# recall date on 1 december
# ordered , immutable , Access by position 
# a tuple store multiple value in a single variable

# tuple = (1,2,3,[1,2,3], "prashil")
# print(tuple)
# print(tuple[3])  # [1, 2, 3]
# print(tuple[1:3]) # (2, 3)
# tuple1=("19" ,) # type tuple , why bcoz value  more than one
# tuple2=("19" ) # type str

# print(type(tuple2))


# built in methods count index

tuple = (10,20,30,20,30,20,20)
print(tuple.count(20))  # 4
print(tuple.index(30))  # 2