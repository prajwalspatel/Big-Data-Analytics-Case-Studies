CREATE DATABASE IF NOT EXISTS bda_module4;
USE bda_module4;

DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    emp_id INT,
    emp_name STRING,
    department STRING,
    salary DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

LOAD DATA LOCAL INPATH 'data/employees.csv'
INTO TABLE employees;

SELECT * FROM employees;

SELECT emp_id, emp_name, department, salary
FROM employees
WHERE salary > 50000
ORDER BY salary DESC;
