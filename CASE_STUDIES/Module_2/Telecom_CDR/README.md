# Telecom Call Drop Analysis using Hadoop Streaming

## Aim
Analyze call detail records (CDRs) and count dropped calls for each mobile tower using the Hadoop Streaming MapReduce model.

## Input format
Each line contains:
`CALL_ID TOWER_ID STATUS`

Example:
`CALL001 TOWER_A SUCCESS`

## Files
- `data/cdr_logs.txt` – sample call detail records.
- `code/mapper.py` – emits `TOWER_ID\t1` for each DROPPED call.
- `code/reducer.py` – sums dropped calls for each tower.
- `output/cdr_drop_counts.txt` – expected result for the supplied sample.

## Hadoop Streaming execution
Run from this case-study directory with Hadoop configured:
```bash
hdfs dfs -mkdir -p /cdr_input
hdfs dfs -put -f data/cdr_logs.txt /cdr_input/
hdfs dfs -rm -r -f /cdr_output

STREAMING_JAR=$(find "$HADOOP_HOME/share/hadoop/tools/lib" -name 'hadoop-streaming-*.jar' | head -n 1)

hadoop jar "$STREAMING_JAR" \
  -files code/mapper.py,code/reducer.py \
  -mapper "python3 mapper.py" \
  -reducer "python3 reducer.py" \
  -input /cdr_input \
  -output /cdr_output

hdfs dfs -cat /cdr_output/part-*
```

This is a supplementary case study, separate from the two required Module 2 programs.
