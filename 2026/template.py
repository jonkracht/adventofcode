
'''
# Problem description

## Part 1  

## Part 2  

'''

import sys

import logging

logging.basicConfig(level=logging.INFO)

infile = sys.argv[1] if len(sys.argv) >= 2 else "./inputs/1.in"

input = open(infile).read().strip()

logging.info(f"Problem input:\n{input}")

logging.info("Beginning Part 1.")

p1 = 0
logging.info(f"{'Solution to Part 1:':<20} {p1}")

logging.info("Beginning Part 2.")

p2 = 0
logging.info(f"{'Solution to Part 2:':<20} {p2}")
