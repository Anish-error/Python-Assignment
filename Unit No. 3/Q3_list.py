# Create a list of n numbers
n = int(input("Enter how many numbers: "))

lst = []

for i in range(n):
    num = int(input("Enter number: "))
    lst.append(num)

print("Original List:", lst)

# 1. Insert an element
pos = int(input("Enter position to insert: "))
value = int(input("Enter value: "))
lst.insert(pos, value)
print("After Insert:", lst)

# 2. Remove an element
value = int(input("Enter value to remove: "))
lst.remove(value)
print("After Remove:", lst)

# 3. Pop an element
lst.pop()
print("After Pop:", lst)

# 4. Append an element
lst.append(50)
print("After Append:", lst)

# 5. Extend the list
lst.extend([60, 70])
print("After Extend:", lst)

# 6. Sort ascending
lst.sort()
print("Ascending Order:", lst)

# 7. Sort descending
lst.sort(reverse=True)
print("Descending Order:", lst)

# 8. Reverse the list
lst.reverse()
print("Reversed List:", lst)

# 9. Maximum, minimum and sum
print("Maximum:", max(lst))
print("Minimum:", min(lst))
print("Sum:", sum(lst))

# 10. List operations
a = [1, 2, 3]
b = [4, 5, 6]

print("Concatenation:", a + b)
print("Repetition:", a * 2)
print("Indexing:", a[0])
print("Membership:", 2 in a)

# 11. List comprehension
even = [x for x in lst if x % 2 == 0]
odd = [x for x in lst if x % 2 != 0]
square = [x ** 2 for x in lst]

print("Even Numbers:", even)
print("Odd Numbers:", odd)
print("Squares:", square)