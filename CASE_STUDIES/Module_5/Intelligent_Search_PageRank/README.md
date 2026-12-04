# Intelligent Search Engine and PageRank using Spark

This case study is based on the document graph and PageRank workflow in the supplied Module 5 notebook.

## Run
Install PySpark, then run:
`spark-submit code/pagerank_search.py`

## Workflow
1. Create a small collection of documents and directed links.
2. Initialize PageRank scores and iterate with damping factor 0.85.
3. Build text features with Tokenizer, HashingTF and IDF.
4. Search for a keyword and combine PageRank with keyword frequency for a final ranking.

## Implementation note
The supplied five-document example collects graph edges to the driver and performs PageRank iterations in Python; it is not a distributed GraphX implementation. TF-IDF features are calculated, but the final combined ranking uses exact keyword frequency as the relevance score.
