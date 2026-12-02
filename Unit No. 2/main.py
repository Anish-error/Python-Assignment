# Import entire module
import arithmetic

print("Addition:", arithmetic.add(10, 5))
print("Subtraction:", arithmetic.sub(10, 5))
print("Multiplication:", arithmetic.mul(10, 5))
print("Division:", arithmetic.div(10, 5))


# Import selected functions
from arithmetic import add, sub

print("Addition:", add(20, 10))
print("Subtraction:", sub(20, 10))

from student import details, result

details()
result()