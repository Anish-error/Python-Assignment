sec = int(input("Enter Total Second: "))
hrs = sec // 3600 
min = (sec % 3600) // 60
print("Total Second: ",sec)
print("Total Minutes: ",min)
print("Total Hours: ",hrs)