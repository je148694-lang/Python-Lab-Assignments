
# FPL19 - NumPy Array Analyzer

## Objective
Analyze an integer array using NumPy.

## Concepts Used
- NumPy arrays
- Maximum and minimum
- Mean calculation
- Array slicing
- Vectorized operations

## Sample 1 - Positive Numbers

Input:
5
10 20 30 40 50

Output:
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at odd indices: [20 40]
Array after adding 5: [15 25 35 45 55]

## Sample 2 - Negative Numbers and Zero

Input:
6
-10 0 -5 15 20 -20

Output:
Maximum: 20
Minimum: -20
Mean: 0.00
Elements at odd indices: [  0  15 -20]
Array after adding 5: [ -5   5   0  20  25 -15]

## Sample 3 - Mixed Numbers

Input:
7
3 8 12 5 9 15 2

Output:
Maximum: 15
Minimum: 2
Mean: 7.71
Elements at odd indices: [ 8  5 15]
Array after adding 5: [ 8 13 17 10 14 20  7]

## Execution

python fpl19.py

## Installation

pip install numpy
