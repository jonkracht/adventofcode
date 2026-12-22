
'''
# Problem description

## Part 1
Given a map made up of a repeated cell ('roygbv') and list of locations to visit.
Compute how much distance is covered to reach list locations (can only move forward/right).


## Part 2
Reorder list locations to yield maximum distance traveled.

The ordering with maximum distance will occur when all locations of similar type are grouped together.
Iterating over location types, identify farthest from current.
Include trips to same location type.

'''


import sys
import logging

logging.basicConfig(level=logging.INFO)

infile = sys.argv[1] if len(sys.argv) >= 2 else "./inputs/2.in"

input = open(infile).read().strip()

pattern = 'roygbv'

logging.info("Beginning Part 1.")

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

logging.info(f"Solution to Part 1:  {p1}")


# Part 2
p2 = 0

unvisited = list(set(input))  # list of location to visti
loc = 'r'  # starting location

logging.info(f"Beginning Part 2.")
logging.info(f"Starting at location '{loc}'.")

while len(unvisited) > 0:

    logging.info(f"Iterating with {len(unvisited)} unvisited point(s).")

    # Find point in 'unvisited' furthest away
    d = 0
    for pt in unvisited:
        dd = distances[loc][pt]
        if dd > d:
            next_loc = pt
            d = dd

    logging.info(f"Farthest unvisited point from '{
        loc}' is '{next_loc}' with distance {d}.")
    unvisited.remove(next_loc)

    # Compute distance to travel to new point
    p2 += distances[loc][next_loc]
    logging.info(f"Moving {d} to new location '{next_loc}'.")
    logging.info(f"Subtotal is {p2}.")

    # Compute distance to visit all such points
    n = input.count(next_loc)
    logging.info(f"{n-1} additional instances of '{next_loc}' found.")

    p2 += (n - 1) * len(pattern)

    logging.info(f"Moving to '{next_loc}' locations {
        n-1} additional times.")
    logging.info(f"Subtotal is {p2}.")

    loc = next_loc

logging.info(f"Solution to Part 2:  {p2}")
