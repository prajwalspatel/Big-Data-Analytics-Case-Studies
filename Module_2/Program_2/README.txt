Program 2: Social Media Hashtag Count using MapReduce

Aim:
Count hashtags in social media posts using Map, Combine, Shuffle/Sort and Reduce steps.

Files:
- code/hashtag_count.py: local demonstration matching the supplied notebook
- code/mapper.py and code/reducer.py: Hadoop Streaming-compatible mapper/reducer
- data/posts.txt
- output/program2_output.txt

Local demonstration:
python3 code/hashtag_count.py

Hadoop Streaming:
Upload data/posts.txt to HDFS, locate the hadoop-streaming JAR, then submit the mapper/reducer scripts. Example commands:
hdfs dfs -mkdir -p /hashtag_input
hdfs dfs -put -f data/posts.txt /hashtag_input/
hdfs dfs -rm -r -f /hashtag_output
hadoop jar "$HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar" -files code/mapper.py,code/reducer.py -mapper "python3 mapper.py" -reducer "python3 reducer.py" -input /hashtag_input -output /hashtag_output

The notebook's captured output is from the Python local MapReduce demonstration. The Streaming command is provided as a Hadoop execution path and must be run in a configured Hadoop environment.
