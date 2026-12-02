p1 = int(input("Enter First Product Price: "))
q1 = int(input("Enter First Product Quantity: "))
p2 = int(input("Enter Second Product Price: "))
q2 = int(input("Enter Second Product Quantity: "))
p3 = int(input("Enter Third Product Price: "))
q3 = int(input("Enter Third Product Quantity: "))
sub_total1 = p1 * q1
sub_total2 = p2 * q2
sub_total3 = p3 * q3
print("Total of Product 1: ",sub_total1)
print("Total of Product 2: ",sub_total2)
print("Total of Product 3: ",sub_total3)
total = sub_total1 + sub_total2 + sub_total3
discount = total * 0.10
print("Total Discount: ",discount)
total = total - discount
gst = total * 0.18
print("GST Applicable: ",gst)
final_bill = total + gst
print("Total Final Bill: ",final_bill)