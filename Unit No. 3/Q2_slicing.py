# Accept student information
name = input("Enter full name: ")
email = input("Enter email: ")
mobile = input("Enter mobile number: ")

# 1. Extract first name and last name
first = name[:name.find(" ")]
last = name[name.rfind(" ") + 1:]

print("First Name:", first)
print("Last Name:", last)

# 2. Reverse student name
print("Reverse Name:", name[::-1])

# 3. Extract username and domain
username = email[:email.find("@")]
domain = email[email.find("@") + 1:]

print("Username:", username)
print("Domain:", domain)

# 4. Extract last four digits
print("Last Four Digits:", mobile[-4:])

# 5. Positive and negative indexing
print("First Character:", name[0])
print("Last Character:", name[-1])

# 6. String Formatting

# Using f-string
print(f"Student Name: {name}")
print(f"Email: {email}")
print(f"Mobile: {mobile}")

# Using format()
print("Name: {}, Email: {}".format(name, email))

# Using % formatting
print("Mobile Number: %s" % mobile)