# The math module provides access to the mathematical functions defined by the C standard.
#{area:.2f} shows the area rounded to 2 decimal places,without :.2f you'd see a very long decimal.
import math
print("Square root of 225:", math.sqrt(225))
print("pi:", math.pi)
print("Round up  6.3:", math.ceil(6.3))
print("Round down 6.7:", math.floor(6.7))
Radius = 7
area = math.pi * Radius ** 2
print(f"If a Ball's radius is {Radius}, then it's area is {area:.2f}")
# The datetime modules[dates and times].
#{now.strftime("%A, %d %B %Y")} turns it to text with chosen format,..%..are placeholders,
#..%A..day name[Friday],..%d..day number[4th],..%B..month[December],..%Y..Year[2026].
#..%H:%M:%S..Hour, Minutes,Seconds[12:51:13]
from datetime import datetime
now =datetime.now()
print("The exact date and time:", now)
print("This is Perfect for timestamp:", now.strftime("%A, %d %B %Y"))
print("The Time is:", now.strftime("%H:%M:%S"))
print("The Year is:", now.year)
# Let's make my own Module.
# Any .py file can be imported by another file.
def greet(name):
    return f"Bonjour {name}!"
def add(a, b):
    return a + b
# VS
import name
print(name.greet("Emily"))
print(name.add(5, 3))
# The VS didn't  work❗❗❗📵📵📵🔞❌❌❌📛🛑🛑🛑