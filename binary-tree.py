#binary tree
import random
# Size of the list
list_length = int(input("list length"))
# Creating a list of size n using range
a = list(range(list_length))
x = (random.choice(a))
y = 2
z = list_length / 2

while x != y:
  if y <= x:
    y = y + 1
    y = y * 2
    print(x, y)
  elif y >= x:
    y = y + 1
    y = y / 2
    print(x, y)