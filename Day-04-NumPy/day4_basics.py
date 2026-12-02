import numpy as np

# SECTION 1: INTRODUCTION TO NUMPY

# Check the installed NumPy version
print("NumPy Version:", np.__version__)

# A Python list can contain different data types
data = [10, "DNA", 3.5, True]
print("\nPython List:")
print(data)

# A NumPy array is designed for numerical operations
numbers = np.array([10, 20, 30, 40])
print("\nNumPy Array:")
print(numbers)

# SECTION 2: PYTHON LISTS VS NUMPY ARRAYS

# Multiplication of a Python list repeats its elements
python_numbers = [10, 20, 30]
print("\nPython List Multiplication:")
print(python_numbers * 2)

# Multiplication of a NumPy array multiplies each element
numpy_numbers = np.array([10, 20, 30])
print("\nNumPy Array Multiplication:")
print(numpy_numbers * 2)

# Addition behaves differently too
python_list = [1, 2, 3]
numpy_array = np.array([1, 2, 3])
print("\nPython List Addition:")
print(python_list + python_list)
print("\nNumPy Array Addition:")
print(numpy_array + numpy_array)

# SECTION 3: CREATING NUMPY ARRAYS

# Convert a Python list into a NumPy array
numbers = np.array([1, 2, 3, 4, 5])
print("\nArray from List:")
print(numbers)

# Create an array filled with zeros
zeros = np.zeros(5)
print("\nArray of Zeros:")
print(zeros)

# Create an array filled with ones
ones = np.ones(4)
print("\nArray of Ones:")
print(ones)

# Generate numbers from 0 to 10 with a step of 2
sequence = np.arange(0, 10, 2)
print("\nGenerated Sequence:")
print(sequence)

# Generate reproducible random numbers
rng = np.random.default_rng(42)
random_numbers = rng.random(5)
print("\nRandom Numbers:")
print(random_numbers)

# SECTION 4: UNDERSTANDING ARRAY PROPERTIES

# One-dimensional array
one_d = np.array([10, 20, 30])
print("\nOne-Dimensional Array:")
print(one_d)
print("Dimensions:", one_d.ndim)
print("Shape:", one_d.shape)
print("Total Elements:", one_d.size)
print("Data Type:", one_d.dtype)

# Two-dimensional array
two_d = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\nTwo-Dimensional Array:")
print(two_d)
print("Dimensions:", two_d.ndim)
print("Shape:", two_d.shape)
print("Total Elements:", two_d.size)
print("Data Type:", two_d.dtype)

# SECTION 5: VECTORIZED OPERATIONS

# Vectorization means applying an operation to an entire array
# without writing an explicit Python loop for each element.
numbers = np.array([1, 2, 3, 4, 5])
result = numbers * 10
print("\nVectorized Multiplication:")
print(result)

# Different arithmetic operations
a = np.array([10, 20, 30])
print("\nAddition:")
print(a + 5)
print("Subtraction:")
print(a - 5)
print("Multiplication:")
print(a * 2)
print("Division:")
print(a / 10)
print("Power:")
print(a ** 2)

# SECTION 6: ELEMENT-WISE OPERATIONS

# NumPy performs operations between corresponding elements.
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
print("\nElement-Wise Addition:")
print(a + b)
print("Element-Wise Multiplication:")
print(a * b)

# SECTION 7: NUMPY BROADCASTING

# Broadcasting allows NumPy to perform operations between
# arrays with compatible shapes.
# Example 1: Adding a scalar to a two-dimensional array

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print("\nScalar Broadcasting:")
print(a + 10)

# Example 2: Broadcasting a 1D array across rows
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b = np.array([1, 2, 3])

print("\nArray Broadcasting:")
print(a + b)

# SECTION 8: BROADCASTING IN STRUCTURAL BIOLOGY

# Molecular coordinates can be represented as an (N, 3) array.
# N = number of atoms
# 3 = x, y, z coordinates
coordinates = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print("\nOriginal Molecular Coordinates:")
print(coordinates)

# Translation vector:
# Shift x by 10, y by 0, and z by 5.
shift = np.array([10, 0, 5])
new_coordinates = coordinates + shift
print("\nTranslated Coordinates:")
print(new_coordinates)

# SECTION 9: INDEXING AND SLICING

# One-dimensional array
numbers = np.array([10, 20, 30, 40, 50])
print("\nOne-Dimensional Indexing:")
print("First Element:", numbers[0])
print("Third Element:", numbers[2])
print("Last Element:", numbers[-1])
print("\nOne-Dimensional Slicing:")
print("Elements from Index 1 to 3:", numbers[1:4])
print("First Three Elements:", numbers[:3])
print("Last Two Elements:", numbers[-2:])

# Two-dimensional array
coordinates = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\nTwo-Dimensional Array:")
print(coordinates)

# Access an entire row
print("\nFirst Row:")
print(coordinates[0, :])

# Access an entire column
print("\nSecond Column:")
print(coordinates[:, 1])

# Access an individual element
print("\nElement at Row 2, Column 3:")
print(coordinates[1, 2])



