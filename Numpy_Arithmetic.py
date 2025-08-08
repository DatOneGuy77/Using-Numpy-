"""
Erick Gonzalez Cruz
08/04/2025
File: 
"""
import numpy as np

# Scalar arithmetic

array = np.array([1, 2, 3])

print(array + 1)
print(array - 2)
print(array * 3)
print(array / 4)
print(array ** 5)
print("-" * 100)

# Vecterized math functions

array2 = np.array([1.01, 2.5, 3.99])

print(np.sqrt(array2))
print(np.round(array2)) #or np.floor to round down so 3.99 would be 3

print("-" * 100)

# Execise
radii = np.array([1, 2, 3])

print(np.pi * radii ** 2) # area of a circle 
print("-" * 100)

#Element wise arithmetic

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(arr1 + arr2)
print(arr1 - arr2)
print(arr1 * arr2)
print(arr1 / arr2)
print(arr1 ** arr2)

print("-" * 100)
#Comparison operators

scores = np.array([69, 13, 79, 94, 100, 83])

print(scores == 100)
print(scores >= 60)

scores[scores < 60] = 0
print(scores)