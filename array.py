import array as arr

num= arr.array('i' , [1,3,5,7,9,3])
print("OG array: ", num)

print("Number of occurences of the number 3 in the array: ", num.count(3))

num.reverse()
print("The reversed array: ",num)

num.insert(3,19)
print(num)

num.append(14)
print(num)

num.pop(2)
print(num)

num.remove(9)
print(num)