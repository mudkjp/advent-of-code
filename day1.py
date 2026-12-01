from collections import Counter
from math import prod

with open("day1.txt") as file:
    lines = file.readlines()
    counter = Counter([int(line.strip()) for line in lines if line.strip().isdigit()])
    sorted_numbers = sorted(counter, key=counter.get)
    print("part 1:", prod(sorted_numbers[-3:]))
    print("part 2:", prod(sorted_numbers[:3]))