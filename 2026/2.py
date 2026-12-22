
'''
# Problem description

## Part 1

## Part 2

'''


import sys


infile = sys.argv[1] if len(sys.argv) >= 2 else "./inputs/2.in"

input = open(infile).read().strip()

pattern = 'roygbv'

# Compute nested dictionary of distances between points in pattern
distances = {}

for i, p in enumerate(pattern):
    dd = {}
    for ii, pp in enumerate(pattern):
        delta = ii - i
        dd[pp] = delta if delta > 0 else delta + len(pattern)

    distances[p] = dd

# Iterate through input list and sum distances
p1, loc = 0, 'r'
for next_loc in list(input):
    p1 += distances[loc][next_loc]

    loc = next_loc

print(f"Solution to Part 1:  {p1}")


# Part 2
p2 = 0

unvisited = list(set(input))  # list of location to visti
loc = 'r'  # starting location

print(f"\n---\nPart 2:")
print(f"\nBeginning at location {loc}.")

while len(unvisited) > 0:

    # Find point in 'unvisited' furthest away
    d = 0
    for pt in unvisited:
        dd = distances[loc][pt]
        if dd > d:
            next_loc = pt
            d = dd

    print(f"\nFarthest unvisited point from '{
          loc}' is '{next_loc}' with distance {d}.")
    unvisited.remove(next_loc)

    # Compute distance to travel to new point
    p2 += distances[loc][next_loc]
    print(f"Moving to new location '{next_loc}'.")
    print(f"Current subtotal is {p2}.")

    # Compute distance to visit all such points
    n = input.count(next_loc)
    p2 += (n-1) * 6

    print(f"Moving to '{next_loc}' locations {
          n-1} times.")
    print(f"Current subtotal is {p2}.")

    loc = next_loc

print(f"\nSolution to Part 2:  {p2}")
