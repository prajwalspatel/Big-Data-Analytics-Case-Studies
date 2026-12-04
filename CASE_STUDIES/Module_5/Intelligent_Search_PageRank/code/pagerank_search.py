from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, split, size, filter, max, desc
from pyspark.ml.feature import Tokenizer, HashingTF, IDF

spark = SparkSession.builder.appName("PageRankSearchEngine").getOrCreate()

try:
    documents = [
        (1, "Spark Big Data Processing Framework"),
        (2, "Python Programming and Machine Learning"),
        (3, "Big Data Analytics using Spark"),
        (4, "Machine Learning and Artificial Intelligence"),
        (5, "Spark Data Processing and Analytics")
    ]
    doc_df = spark.createDataFrame(documents, ["doc_id", "content"])

    links = [
        (1, 2), (1, 3), (2, 3), (2, 4), (3, 1),
        (3, 5), (4, 5), (5, 1), (5, 3)
    ]
    link_df = spark.createDataFrame(links, ["source", "destination"])

    n_docs = doc_df.count()
    damping = 0.85
    ranks = {i: 1.0 / n_docs for i in range(1, n_docs + 1)}

    outdegrees = {
        row["source"]: row["count"]
        for row in link_df.groupBy("source").count().collect()
    }
    edges = [
        (row["source"], row["destination"])
        for row in link_df.collect()
    ]

    for _ in range(10):
        new_ranks = {i: (1 - damping) / n_docs for i in range(1, n_docs + 1)}
        for source, destination in edges:
            new_ranks[destination] += damping * ranks[source] / outdegrees[source]
        ranks = new_ranks

    rank_df = spark.createDataFrame(
        [(key, float(value)) for key, value in ranks.items()],
        ["doc_id", "PageRank"]
    )

    tokenizer = Tokenizer(inputCol="content", outputCol="words")
    words_df = tokenizer.transform(doc_df)
    hashing = HashingTF(inputCol="words", outputCol="rawFeatures", numFeatures=100)
    featurized = hashing.transform(words_df)
    idf = IDF(inputCol="rawFeatures", outputCol="tfidf")
    tfidf_df = idf.fit(featurized).transform(featurized)
    print("TF-IDF FEATURES")
    tfidf_df.select("doc_id", "content", "tfidf").show(truncate=False)

    keyword = "Spark"
    keyword_scores = doc_df.withColumn(
        "Relevance",
        size(filter(split(lower(col("content")), " "), lambda word: word == keyword.lower())).cast("double")
    )
    combined = keyword_scores.join(rank_df, "doc_id")
    max_relevance = combined.agg(max("Relevance")).first()[0]
    combined = combined.withColumn("Normalized_Relevance", col("Relevance") / max_relevance)
    combined = combined.withColumn(
        "Final_Score",
        0.5 * col("PageRank") + 0.5 * col("Normalized_Relevance")
    )

    print("FINAL SEARCH RANKING")
    combined.orderBy(desc("Final_Score")).select(
        "doc_id", "content", "PageRank", "Relevance", "Final_Score"
    ).show(truncate=False)
finally:
    spark.stop()
