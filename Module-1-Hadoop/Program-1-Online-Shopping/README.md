# Program 1 – Online Shopping Website Data

## Aim
Classify customer details, product reviews and transaction records as structured, unstructured and semi-structured data, and compare their storage requirements and ease of analysis.

## Classification
| Dataset | Format | Classification |
|---|---|---|
| Customer details | CSV | Structured |
| Product reviews | Plain text | Unstructured |
| Transaction records | JSON | Semi-structured |

## Files
- `customer_details.csv` – sample customer records
- `product_reviews.txt` – sample product review text
- `transaction_records.json` – sample transaction documents
- `expected_output.txt` – key classification and analysis points

## Run
Open `../Module1_Practical_Case_Studies.ipynb` in Google Colab/Jupyter and run the Program 1 cells. The notebook also creates equivalent sample input files in its runtime.

## Main observation
CSV is generally easiest for tabular analysis because it follows a consistent row-and-column structure. JSON is machine-readable but may need parsing/flattening. Plain-text reviews usually need text processing or NLP before they can be analyzed systematically.
