# 30 TASK of frozenset word file

# a = {1,2,3,4}
# b = frozenset(a)
# print(b)  # frozenset({1, 2, 3, 4})
# print(type(a)) # <class 'set'>
# print(type(b)) # <class 'frozenset'>

# 1.	Create a frozenset containing the integers 10, 20, 30, 40 and 50. Print it.

# a = ([10,20,30,40,50])
# print(a)


# 2. 	Create a frozenset from a list containing repeated numbers. Verify that duplicates are removed.

# numbers = [10, 20, 20, 30, 40, 40, 50]
# b = frozenset(numbers)
# print(b)

# 3.	Create a frozenset from a tuple of five city names.

# cities = ("Nagpur","Pune","Hyderabad","Mumbai","Bhopal")
# a = frozenset(cities)
# print(a)

# 4.	Create a frozenset from the string "programming" and display its unique characters.

# str = "programming"
# a = frozenset(str)
# print(a)

# 5.	Create an empty frozenset and display its type.

# empty = frozenset()
# print(type(empty))

# GPT [practice] question justt

# a = set()
# b = frozenset()
# c = {10}
# d = {}

# print(type(a)) # <class 'set'>
# print(type(b)) # <class 'frozenset'>
# print(type(c)) # <class 'set'>
# print(type(d)) # <class 'dict'>

# GPT [practice] question justt

# 6.	Use len() to count the number of unique elements in a frozenset.
# num = frozenset([10,20,30,10,20,40])
# print(len(num))

# 7.	Check whether the number 25 exists in a frozenset.
# num = frozenset([10,20,25,30,40])
# print(25 in num)

# 8.	Iterate through a frozenset of programming languages using a for loop.

# languages = frozenset(["Python", "Java", "C++", "JavaScript", "PHP"])
# for i in languages:
#     print(i)

# 9.	Create two different frozensets and print their types using type().

# a = frozenset([10, 20, 30, 40])
# b = frozenset([50, 60, 70, 80])
# print(type(a))
# print(type(b))

# 10.	Try to access an element using an index. Observe and explain the error.

# num = frozenset([10,20,30,40])
# print(num[1]) # TypeError: 'frozenset' object is not subscriptable

