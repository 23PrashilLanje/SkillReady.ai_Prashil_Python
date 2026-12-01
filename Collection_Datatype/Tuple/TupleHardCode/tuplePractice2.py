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
# print(tuple.count(20))  # 4
# print(tuple.index(30))  # 2


# Built in functions tuple

# print(len(tuple))  #  7
# print(min(tuple))  #  10
# print(max(tuple))  #  30
# print(sum(tuple))  #  150
# print(sorted(tuple)) # [10, 20, 20, 20, 20, 30, 30]


#####################

# a = (1,2,3)     
# b = (4,5,6)     
# print(a+b)      #(1, 2, 3, 4, 5, 6)
# print(a*4)       # (1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3)
# print(2 in b)    # False
# print(5 not in a)   # True0


################

tuple1 =("c","c++","java","python")
for i in tuple1:
    print(i)


for index,tuple1 in enumerate(tuple1):
    print(index,tuple1) # ye dono variable hai
    #   enumerate print all value ek sath , jaise ki index and uska data
    