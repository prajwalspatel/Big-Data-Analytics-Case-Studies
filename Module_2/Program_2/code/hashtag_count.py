import re
import sys
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
POSTS_FILE = BASE_DIR / "data" / "posts.txt"
HASHTAG = re.compile(r"#\w+")

def map_fn(line):
    for tag in HASHTAG.findall(line):
        yield tag.lower(), 1

def combine_fn(pairs):
    combined = defaultdict(int)
    for key, value in pairs:
        combined[key] += value
    return list(combined.items())

def shuffle_fn(pairs):
    groups = defaultdict(list)
    for key, value in pairs:
        groups[key].append(value)
    return dict(sorted(groups.items()))

def reduce_fn(key, values):
    return key, sum(values)

def run_demo():
    with POSTS_FILE.open(encoding="utf-8") as f:
        posts = [line.strip() for line in f if line.strip()]

    mapper_splits = [posts[i::3] for i in range(3)]
    combined_pairs = []
    for index, split in enumerate(mapper_splits, start=1):
        mapped = [pair for line in split for pair in map_fn(line)]
        combined = combine_fn(mapped)
        print(f"Mapper {index}: {len(split)} posts -> {len(mapped)} pairs -> {len(combined)} after combiner")
        combined_pairs.extend(combined)

    grouped = shuffle_fn(combined_pairs)
    results = [reduce_fn(key, values) for key, values in grouped.items()]
    results.sort(key=lambda item: (-item[1], item[0]))

    print("\nHASHTAG FREQUENCY")
    print(f"{'Hashtag':<16}{'Count':<7}")
    print("-" * 32)
    for tag, count in results:
        print(f"{tag:<16}{count:<7}{'*' * count}")
    if results:
        print(f"\nMost used hashtag: {results[0][0]} ({results[0][1]} times)")

def streaming_mapper():
    for line in sys.stdin:
        for key, value in map_fn(line):
            print(f"{key}\t{value}")

def streaming_reducer():
    current, total = None, 0
    for line in sys.stdin:
        key, raw_value = line.rstrip("\n").split("\t", 1)
        value = int(raw_value)
        if key == current:
            total += value
        else:
            if current is not None:
                print(f"{current}\t{total}")
            current, total = key, value
    if current is not None:
        print(f"{current}\t{total}")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "demo"
    if mode == "mapper":
        streaming_mapper()
    elif mode == "reducer":
        streaming_reducer()
    else:
        run_demo()
