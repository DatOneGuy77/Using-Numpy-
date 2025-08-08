"""
Erick Gonzalez Cruz
08/06/2025
File:
"""
import numpy as np

rng = np.random.default_rng(seed=1)

print(rng.integers(low=1, high=101, size=(3, 2)))
print("-" *100)

np.random.seed(seed=1)
print(np.random.uniform(low=-1, high=1, size=(3, 2)))
print("-" *100)

array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)
print("-" *100)

fruits = np.array(["🍎", "🍊", "🍌", "🍓", "🍍"])
fruits = rng.choice(fruits, size= (3, 3))
print(fruits)