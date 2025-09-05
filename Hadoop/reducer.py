import sys
from collections import defaultdict

color_count = defaultdict(int)

for line in sys.stdin:
    color, count = line.strip().split("\t")
    color_count[color] += int(count)

for color, total in color_count.items():
    print(f"{color}\t{total}")
