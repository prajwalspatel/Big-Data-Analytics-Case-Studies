#!/usr/bin/env python3
import re
import sys

pattern = re.compile(r"#\w+")
for line in sys.stdin:
    for tag in pattern.findall(line):
        print(f"{tag.lower()}\t1")
