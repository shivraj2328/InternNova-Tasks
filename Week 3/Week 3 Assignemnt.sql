CREATE DATABASE week3_asignment;
USE week3_asignment;
CREATE TABLE Employees (
    emp_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    hire_date DATE
);
INSERT INTO Employees (emp_id, first_name, last_name, department, salary, hire_date) VALUES
(101, 'Aarav', 'Sharma', 'Data Analytics', 65000, '2024-01-15'),
(102, 'Priya', 'Patel', 'Marketing', 52000, '2023-01-01'),
(103, 'Rohan', 'Deshmukh', 'Data Analytics', 72000, '2022-01-10'),
(104, 'Sneha', 'Kulkarni', 'Finance', 60000, '2024-01-12'),
(105, 'Vikram', 'Joshi', 'IT', 58000, '2023-08-12');

SELECT * FROM Employees;

SELECT first_name, last_name, department, salary FROM Employees;

SELECT 
    emp_id AS Employee_ID, 
    CONCAT(first_name, ' ', last_name) AS Full_Name,
    department AS Dept,
    Salary AS Monthly_Salary
FROM Employees;

SELECT emp_id, first_name, last_name, department, salary
FROM Employees
WHERE salary >= 60000;

SELECT emp_id, first_name, last_name, department, hire_date
FROM Employees
WHERE department <> 'Marketing'
    AND hire_date > '2023-01-01'


SELECT emp_id, first_name, last_name, department, salary 
FROM Employees
ORDER BY salary DESC, first_name ASC;

SELECT 
    COUNT(*) AS total_employees,
    SUM(salary) AS total_payroll,
    AVG(salary) AS average_salary,
    MIN(salary) AS lowest_salary,
    MAX(salary) AS highest_salary
FROM Employees;