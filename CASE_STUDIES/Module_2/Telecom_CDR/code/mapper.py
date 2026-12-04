#!/usr/bin/env python3
import sys

for line in sys.stdin:
    fields = line.strip().split()
    if len(fields) != 3:
        continue

    call_id, tower_id, status = fields
    if status.upper() == "DROPPED":
        print(f"{tower_id}\t1")
