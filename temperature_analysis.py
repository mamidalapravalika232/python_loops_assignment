# =====================================
# Temperature Data Processing Assignment
# =====================================

import numpy as np
import time

# =====================================================
# TASK 1: Create Array and Basic Math
# =====================================================

print("----- TASK 1 -----")

# Create NumPy array
temps_celsius = np.array([22, 25, 28, 24, 26])

# Convert to Fahrenheit
temps_fahrenheit = temps_celsius * 1.8 + 32

# Calculate average Fahrenheit
avg_fahrenheit = np.round(np.mean(temps_fahrenheit), 1)

# Display results
print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)
print("Average Fahrenheit:", avg_fahrenheit)


# =====================================================
# TASK 2: Array Shape and Statistics
# =====================================================

print("\n----- TASK 2 -----")

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

# Shape
print("Shape:", scores.shape)

# Total elements
print("Total elements:", scores.size)

# Highest and lowest
highest = np.max(scores)
lowest = np.min(scores)

print("Highest score:", highest)
print("Lowest score:", lowest)

# Range
score_range = highest - lowest
print("Range:", score_range)


# =====================================================
# TASK 3: Performance Comparison
# =====================================================

print("\n----- TASK 3 -----")

# NumPy array
numpy_array = np.arange(1, 50001)

# Python list
python_list = list(range(1, 50001))

# NumPy timing
start_numpy = time.time()
numpy_sum = np.sum(numpy_array)
end_numpy = time.time()

numpy_time = end_numpy - start_numpy

# Python timing
start_python = time.time()
python_sum = sum(python_list)
end_python = time.time()

python_time = end_python - start_python

# Speed comparison
speed_factor = python_time / numpy_time

# Display results
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)

print(f"NumPy time: {numpy_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")

print(f"NumPy is {speed_factor:.1f}x faster")