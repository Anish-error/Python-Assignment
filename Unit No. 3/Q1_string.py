# Accept a sentence from user
s = input("Enter a sentence: ")

# 1. Length of string
print("Length:", len(s))

# 2. Uppercase and lowercase
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())

# 3. Remove leading and trailing spaces
print("After removing spaces:", s.strip())

# 4. Replace a word
old = input("Enter word to replace: ")
new = input("Enter new word: ")
print("After replacement:", s.replace(old, new))

# 5. Count occurrences of a character
ch = input("Enter a character: ")
print("Character count:", s.count(ch))

# 6. Check startswith and endswith
start = input("Enter starting substring: ")
end = input("Enter ending substring: ")

print("Starts with:", s.startswith(start))
print("Ends with:", s.endswith(end))

# 7. String concatenation
a = "Hello"
b = "Python"
print("Concatenation:", a + " " + b)

# 8. String repetition
print("Repetition:", a * 3)

# 9. Membership operators
print("'Python' in string:", "Python" in s)
print("'Java' not in string:", "Java" not in s)