# Write a python program to print the value 20 from given nested tuple
# tuple1 = ("Python", [10, 20, 30], (2, 4, 16))

tuple1 = ("Python", [10, 20, 30], (2, 4, 16))

tuple2=tuple1[1]

tuple3=list(tuple2)

for i in tuple3:
    if i==20:
        print(i)
        break