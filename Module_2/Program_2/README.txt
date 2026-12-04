Program 2: Social Media Hashtag Count using MapReduce

Aim:
Count hashtags in social media posts with Map, Combine, Shuffle/Sort and Reduce.

Files:
- code/HashtagCount.java: Hadoop Java MapReduce implementation.
- code/hashtag_count.py: local Python demonstration matching the supplied notebook.
- code/mapper.py and code/reducer.py: Hadoop Streaming-compatible Python mapper/reducer.
- data/posts.txt
- output/program2_output.txt

Hadoop Java MapReduce execution (Hadoop must be running):
mkdir -p build
javac -classpath "$(hadoop classpath)" -d build code/HashtagCount.java
jar -cvf code/hashtagcount.jar -C build .
hdfs dfs -mkdir -p /hashtag_input
hdfs dfs -put -f data/posts.txt /hashtag_input/
hdfs dfs -rm -r -f /hashtag_output
hadoop jar code/hashtagcount.jar HashtagCount /hashtag_input /hashtag_output
hdfs dfs -cat /hashtag_output/part-r-00000

Local demonstration:
python3 code/hashtag_count.py

The supplied notebook's captured output is from the Python local MapReduce demonstration. The Java Hadoop job and Streaming mapper/reducer source are included as Hadoop-native execution options; compile/run them in the configured Hadoop environment to capture cluster output.
