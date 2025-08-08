"""
Erick Gonzalez Cruz
08/05/2025
File: 
"""
import numpy as np

"""
Broadcasting allows Numpy to perform operations on arrays
Wiwth different shapes by virtually expanding dimensions
So they math the larger array's shape
"""

"""
The dimension have the same size
OR
One of the dimensions has a size of 1 
"""

# A row is horizontal (side to side).
# A column is vertical (up and down).

# This array has 2 rows and 4 columns:
array1 = np.array([[1, 2, 3, 4], 
                   [5, 6, 7, 8],
                   [9, 10, 11, 12],
                   [13, 14, 15, 16]])

# This array has 4 rows and 1 column:
array2 = np.array([[1],
                   [2],
                   [3],
                   [4]])

print(array1.shape)
print(array2.shape)

print(array1 * array2) #NOTE in order for this to work we need a 1 or both columns and rows have to match!

print("-" * 100)

arr1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])
arr2 = np.array([[1],
                [2],
                [3],
                [4],
                [5],
                [6],
                [7],
                [8],
                [9],
                [10]])

print(arr1.shape)
print(arr2.shape)

print(arr1 * arr2)