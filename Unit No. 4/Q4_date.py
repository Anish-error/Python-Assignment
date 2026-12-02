import datetime

# Current date and time
now = datetime.datetime.now()

print("Current Date and Time:", now)

# Extract day, month and year
print("Day:", now.day)
print("Month:", now.month)
print("Year:", now.year)

# Calculate difference between two dates
date1 = datetime.date(2026, 12, 2)
date2 = datetime.date(2026, 12, 10)

difference = date2 - date1

print("Date Difference:", difference.days, "days")