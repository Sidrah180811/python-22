myset= {1,2,3}
print(myset)

#set of mixed data types
set2 = {1.0 , "Hello", False , 67}
print(set2)

#Sets cannot have duplicates
set3 = {1,2,3,2,4,5,3}
print(set3)

#sets from a list
set4 = set([1,2,3,2])
print(set4)

#removing a number
set4.pop()
print("After removing the first element")
print(set4)

set4.add(6)
print("After adding an element: ", set4)