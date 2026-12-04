sales = LOAD 'data/sales.txt'
USING PigStorage(',')
AS (product:chararray, amount:int);

filtered_sales = FILTER sales BY amount > 10000;

DUMP filtered_sales;
