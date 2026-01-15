A = {1,3,4,8}
B = {1,2,8,6}

print("Sets after intercection: ")
C = A.intersection(B)
print(C)

print("Sets after union: ")
C = A.union(B)
print(C)

print("Sets after difference: ")
C = B.difference(A)
print(C)

print("Sets after symmetric difference: ")
C = A.symmetric_difference(B)
print(C)