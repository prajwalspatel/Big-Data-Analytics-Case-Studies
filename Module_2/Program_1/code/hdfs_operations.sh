#!/usr/bin/env bash
set -euo pipefail

BASE=/university_assignments
LOCAL=data

echo "1. CREATE DEPARTMENT DIRECTORIES"
hdfs dfs -mkdir -p "$BASE/CSE" "$BASE/ECE" "$BASE/ME"
hdfs dfs -mkdir -p "$BASE/archive"

echo "2. UPLOAD ASSIGNMENT FILES"
hdfs dfs -put -f "$LOCAL/cse_assignment.txt" "$BASE/CSE/"
hdfs dfs -put -f "$LOCAL/ece_assignment.txt" "$BASE/ECE/"
hdfs dfs -put -f "$LOCAL/me_assignment.txt" "$BASE/ME/"

echo "3. LIST AND DISPLAY FILES"
hdfs dfs -ls -R "$BASE"
hdfs dfs -cat "$BASE/CSE/cse_assignment.txt"
hdfs dfs -du -h "$BASE"

echo "4. MOVE A FILE"
hdfs dfs -mv "$BASE/ECE/ece_assignment.txt" "$BASE/archive/"
hdfs dfs -ls -R "$BASE"

echo "5. DELETE THE MOVED FILE AND ARCHIVE DIRECTORY"
hdfs dfs -rm "$BASE/archive/ece_assignment.txt"
hdfs dfs -rmdir "$BASE/archive"

echo "6. FINAL HDFS DIRECTORY LIST"
hdfs dfs -ls -R "$BASE"
