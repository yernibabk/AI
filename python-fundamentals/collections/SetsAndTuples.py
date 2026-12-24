"""
Sets are unordered collections of unique elements, 
while tuples are ordered collections that can contain duplicate elements.
used when you don't want to modify the data, and you want to ensure that the data remains constant throughout the program.
This module provides examples and explanations of how to use sets and tuples in Python.

"""
my_set = {1,2,4,6,7,3,4,1}
print(my_set)
#print(my_set[0])
print(len(my_set))

for e in my_set:
    print(e)

my_set.discard(1)
print(my_set)

my_set.add(20)
print(my_set)
my_set.update([100,200,300])
print(my_set)
print("++++++++++++++++++++++")

my_tuple = (3,2,34,5,6,1,3)
print(my_tuple)
#my_tuple[1] = 121 -> object does not support item assignment  
#print(my_tuple)


