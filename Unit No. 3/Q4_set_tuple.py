# 1. Create a tuple of student roll numbers
t = (1, 2, 3, 4, 5)

print("Student Roll Numbers:", t)

# 2. Tuple indexing
print("First Element:", t[0])

# 3. Tuple slicing
print("Slicing:", t[1:4])

# 4. Tuple concatenation
t2 = (6, 7, 8)
print("Concatenation:", t + t2)

# 5. Create two sets
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("Set A:", A)
print("Set B:", B)

# 6. Set operations
print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)

# 7. Subset and Superset
print("Subset:", A.issubset(B))
print("Superset:", A.issuperset(B))

# 8. Add element
A.add(10)
print("After Adding:", A)

# 9. Remove element
A.remove(10)
print("After Removing:", A)

# 10. Set comprehension
squares = {x**2 for x in range(1, 11) if x % 2 == 0}

print("Squares of Even Numbers:", squares)