# Sales Data Processing using Apache Pig

## Aim
Load a sales dataset and display products whose sales amount is greater than ₹10,000.

## Technology
- Apache Pig 0.17.0
- Java 11
- Pig local execution mode

## Files
- `sales.pig` – Pig Latin program
- `sales.txt` – input data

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

Place `sales.pig` and `sales.txt` in the same working directory, then run:
```bash
!pig -x local sales.pig
```

## Expected output
The four matching records are:
```text
(Laptop,55000)
(Mobile,25000)
(Monitor,12000)
(Printer,18000)
```

## Explanation
1. `LOAD` reads the input file.
2. `PigStorage(',')` reads comma-separated fields.
3. `AS` defines the field names and data types.
4. `FILTER` retains records with amount greater than 10000.
5. `DUMP` displays the filtered records.

## Execution note
This practical was demonstrated in Pig local mode. It does not require an HDFS cluster for this demonstration.
