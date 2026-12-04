#!/usr/bin/env python3
import sys

current_tag = None
total = 0
for line in sys.stdin:
    tag, raw_count = line.rstrip("\n").split("\t", 1)
    count = int(raw_count)
    if tag == current_tag:
        total += count
    else:
        if current_tag is not None:
            print(f"{current_tag}\t{total}")
        current_tag, total = tag, count

if current_tag is not None:
    print(f"{current_tag}\t{total}")
