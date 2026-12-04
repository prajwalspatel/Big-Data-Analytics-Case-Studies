# Module 5 – Apache Spark Practicals

## Notebook and input
- `Module5_Apache_Spark_Practicals.ipynb` – supplied notebook with a small input-setup correction for the streaming case study.
- `transactions.csv` – supplied sample transaction data used by the streaming example.

## Programs included
1. **Movie Review Analysis** – groups ten movie reviews by sentiment; the sample output contains 6 positive and 4 negative reviews.
2. **Website Page Popularity** – counts visits per URL and displays the five most visited pages.
3. **Fraud Detection using Structured Streaming** – reads the uploaded CSV through a file-streaming source and displays transactions with amount greater than ₹50,000. The uploaded sample contains six records above this threshold.
4. **Intelligent Search Engine and PageRank** – creates a small document-link graph, calculates PageRank with damping factor 0.85, and combines PageRank with keyword occurrence relevance.

## Run
1. Open the notebook in Google Colab.
2. Run cells in order.
3. When the streaming setup cell prompts for a file, upload this folder's `transactions.csv`.
4. Continue through the streaming cells. The notebook reads the CSV header and uses the input directory created by the setup cell.

## Implementation notes
- Fraud detection is a demonstration rule based on transaction amount only. It does not implement geographical velocity checks, historical-profile joins or Kafka integration.
- The PageRank loop is implemented in Python on the driver for this five-document example, not with distributed GraphX.
- TF-IDF features are calculated and displayed, while the final ranking in the supplied code uses exact keyword frequency as its relevance score.
