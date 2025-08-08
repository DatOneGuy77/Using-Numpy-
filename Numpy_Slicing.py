"""
Erick Gonzalez Cruz
08/04/2025
File: 
"""

import numpy as np

array = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10, 11, 12], 
                  [13, 14, 15, 16]])

# print(array.ndim) #to check what dimension the array has!

# array[start:end:step]
# print(array[::-1])

# array(row, colummn)
# print(array[:, ::-3])

#array
print(array[2:, 2:])