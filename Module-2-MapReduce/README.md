# Module 2 – Hadoop HDFS and MapReduce

## Notebook
- `Module2_HDFS_and_MapReduce.ipynb`

## Programs in the notebook
1. **University Assignment Storage using Hadoop HDFS** – creates department directories, uploads sample assignment files, lists and reads files, reports disk usage, moves files and deletes sample files/directories. The program uses real `hdfs` commands when Hadoop is installed; otherwise it runs a clearly labelled local-folder simulation.
2. **Social Media Hashtag Analysis (Word Count MapReduce)** – demonstrates mapper, combiner, shuffle/sort and reducer logic with sample social-media posts. It also defines Hadoop Streaming mapper/reducer modes.

## Run
Open the notebook in Google Colab or Jupyter and run the two code cells in order.

## Execution note
The output included in the supplied notebook indicates **SIMULATED HDFS (local folder)**. The hashtag demo runs its standalone Python simulation by default. The presence of Hadoop Streaming mapper/reducer functions does not mean a full Hadoop Streaming job was submitted.
