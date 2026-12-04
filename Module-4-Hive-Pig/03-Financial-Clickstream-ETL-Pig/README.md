# Financial Clickstream ETL Pipeline using Apache Pig

## Aim
Read website access logs, extract relevant fields, discard invalid and unsuccessful records, remove bot traffic, and mask IP information.

## Technology
- Apache Pig 0.17.0
- Java 11
- Pig local execution mode

## Files
- `clickstream.pig` – Pig Latin ETL pipeline
- `banking_logs.txt` – sample server log input

## Setup (Google Colab)
```bash
!apt-get update -qq
!apt-get install -y openjdk-11-jdk
!wget -q https://downloads.apache.org/pig/pig-0.17.0/pig-0.17.0.tar.gz
!tar -xzf pig-0.17.0.tar.gz
```

Configure environment:
```python
import os
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-11-openjdk-amd64"
os.environ["PIG_HOME"] = "/content/pig-0.17.0"
os.environ["PATH"] += ":/content/pig-0.17.0/bin"
```

Place both files in the working directory and run:
```bash
!pig -x local clickstream.pig
```

## Processing steps
1. **Extract:** Read each log line and extract IP, timestamp, HTTP method, URL, status code, and user agent with regular expressions.
2. **Validate:** Remove malformed records with missing fields.
3. **Filter:** Keep successful HTTP responses (status 200–299).
4. **Clean:** Exclude user agents containing bot, crawler, or spider.
5. **Mask:** Partially mask the IP field before displaying the sanitized records.

## Observed output
The executed sample produced three retained records:
```text
192.168xxx.xxx, 03/Dec/2026:10:00:00 +0000, GET, /login, 200, Mozilla/5.0
192.168xxx.xxx, 03/Dec/2026:10:05:00 +0000, POST, /transfer, 200, Chrome/120
192.168xxx.xxx, 03/Dec/2026:10:20:00 +0000, GET, /dashboard, 200, Safari/17
```

The 404 response, Googlebot request, and malformed log line are removed.

## Execution note and limitation
This recorded demonstration uses Pig local mode and `DUMP` to display the sanitized records. It is not a Kafka pipeline or a Hadoop/HDFS deployment. The masking expression is the same one used in the executed demonstration; it is a simple demonstration mask, not a production-grade anonymization method.
