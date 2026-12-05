
# FPL20 - Pandas Filtering and Sorting

## Objective
Filter and sort student records using Pandas.

## Eligibility Criteria
- Marks must be at least 60.
- Attendance must be at least 75%.

## Concepts Used
- Pandas DataFrame
- Data filtering
- Sorting
- Multiple conditions
- Counting eligible students

## Sample 1 - Eligible Students

Input:
5
Rahul 85 90
Aman 70 80
Priya 55 90
Sneha 92 95
Rohan 65 70

Output:
 Name  Marks  Attendance
Sneha     92        95.0
Rahul     85        90.0
Aman      70        80.0
Total Eligible Students: 3

## Sample 2 - No Eligible Students

Input:
3
Rahul 45 90
Aman 80 60
Priya 50 70

Output:
No Eligible Students
Total Eligible Students: 0

## Sample 3 - Tied Marks

Input:
5
Rahul 85 90
Aman 90 80
Priya 85 95
Sneha 90 90
Rohan 85 80

Output:
 Name  Marks  Attendance
 Aman     90        80.0
Sneha     90        90.0
Priya     85        95.0
Rahul     85        90.0
Total Eligible Students: 4

## Execution

python fpl20.py

## Installation

pip install pandas
