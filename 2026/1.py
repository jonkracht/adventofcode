
'''
# Problem description

## Part 1  
Find the three most-often occuring integers in a list.
Solution is the product.

Use "Counter" container from collections module.

## Part 2  
Find the three least-often occuring items in the list and solution is once again their product.

'''


import sys
from collections import Counter

infile = sys.argv[1] if len(sys.argv) >= 2 else "./inputs/1.in"

input = open(infile).read().strip().split()
# print(input)


# Solution Part 1

# Use built-in Couter object
counts = Counter(input)
# print(counts)

p1 = 1

print("\nMost common values and counts:")
for c in counts.most_common(3):
    print(c)
    p1 *= int(c[0])

print(f"{'\nSolution to Part 1:':<20} {p1}")


# Solution Part 2

p2 = 1

print("\nLeast common values and counts:")
for c in counts.most_common()[:-3-1:-1]:
    print(c)
    p2 *= int(c[0])

print(f"{'\nSolution to Part 2:':<20} {p2}")
