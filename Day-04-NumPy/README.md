# Day 4 — NumPy for Scientific Computing

## Overview

This day focuses on learning NumPy, a fundamental Python library for numerical and scientific computing. The exercises explore how NumPy arrays work, how they differ from standard Python lists, and how they support efficient mathematical operations on scientific data.

## Topics Covered

### 1. Introduction to NumPy
- Importing NumPy
- Checking the NumPy version
- Creating NumPy arrays from Python lists
- Understanding the difference between lists and arrays

### 2. Creating NumPy Arrays
- `np.array()`
- `np.zeros()`
- `np.ones()`
- `np.arange()`
- Generating random numbers with `np.random.default_rng()`

### 3. Understanding Array Properties
- `ndim` — number of dimensions
- `shape` — dimensions of an array
- `size` — total number of elements
- `dtype` — data type of array elements

### 4. Vectorized Operations
- Performing arithmetic operations on entire arrays
- Addition, subtraction, multiplication, and division
- Element-wise operations between arrays
- Understanding why NumPy is useful for numerical calculations

### 5. Broadcasting
- Understanding NumPy broadcasting
- Performing operations between arrays with compatible shapes
- Adding a scalar to every array element
- Broadcasting a one-dimensional array across a two-dimensional array
- Applying translation vectors to coordinate arrays

### 6. Indexing and Slicing
- Accessing individual array elements
- Using positive and negative indexing
- Extracting portions of one-dimensional arrays
- Working with two-dimensional coordinate arrays

## Scientific Applications

NumPy is widely used in scientific computing, bioinformatics, and structural biology.

Its applications include:

- Processing numerical biological data
- Representing molecular coordinates as arrays
- Performing mathematical operations on experimental datasets
- Handling multidimensional biological data
- Preparing numerical data for scientific analysis and visualization

## Practical Learning Example

One exercise involved representing three-dimensional coordinates as a NumPy array and applying a translation vector:

```python
coordinates = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

shift = np.array([10, 0, 5])

new_coordinates = coordinates + shift
```

NumPy broadcasting applies the translation vector to every coordinate row without requiring an explicit loop.

## Key Learning Outcome

Developed a foundational understanding of NumPy arrays, array properties, vectorized operations, broadcasting, and indexing, with examples connected to scientific data and molecular coordinate representation.

## File

- `day4_basics.py` — Practical exercises covering NumPy fundamentals.
