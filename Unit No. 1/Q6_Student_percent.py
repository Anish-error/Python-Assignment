per = float(input("Enter your Percentage: "))
if 0 <= per <= 100:
    if 81 <= per <= 100:
        print("Grade A")
    elif 71 <= per <= 80:
        print("Grade B")
    elif 61 <= per <= 70:
        print("Grade C")
    elif 51 <= per <= 60 :
        print("Grade D")
    elif 35 < per <= 50:
        print("Grade E")
    else:
        print("You Failed...")
else:
    print("Enter Percentage Between 0 and 100...")