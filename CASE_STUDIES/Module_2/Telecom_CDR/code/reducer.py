#!/usr/bin/env python3
import sys

current_tower = None
total = 0

for line in sys.stdin:
    fields = line.rstrip("\n").split("\t")
    if len(fields) != 2:
        continue

    tower, raw_count = fields
    count = int(raw_count)

    if current_tower == tower:
        total += count
    else:
        if current_tower is not None:
            print(f"{current_tower}\t{total}")
        current_tower = tower
        total = count

if current_tower is not None:
    print(f"{current_tower}\t{total}")
