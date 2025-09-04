# Write a python program to Sort a tuple of tuples by the second item.
# tuple1 = (('a', 21),('b', 37),('c', 11), ('d',29))

# Original tuple of tuples

tuple1 = (('a', 21),('b', 37),('c', 11), ('d',29))

# Convert to list for sorting
list1 = list(tuple1)

# Sort by second item using lambda function
list1.sort(key=lambda x: x[1])

# Convert back to tuple
sorted_tuple = tuple(list1)

# Display the result
print("Sorted tuple:", sorted_tuple)
