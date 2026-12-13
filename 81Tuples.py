#to create tuples we  use () for one element we should use , like (2,)
#If you remove the comma, you will tell Python to create a variable, not a tuple
my_tuple = (1, 10, 100, 1000) #tuple

print(my_tuple[0]) #prints 0 index
print(my_tuple[-1]) #prints negative index
print(my_tuple[1:]) #prints 1 index to rests
print(my_tuple[:-2]) #prints -2 index to rest

for elem in my_tuple:
    print(elem)
