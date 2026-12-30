# Product of Array Except Self

## Problem Statement

Given an integer array, construct an output array such that
each output element contains the product of all input
elements except the element at the same index.

The algorithm must not use division.

## Example

Input:

```text
[1, 2, 3, 4]
```

Output:

```text
[24, 12, 8, 6]
```

Explanation:

```text
Index 0: 2 × 3 × 4 = 24
Index 1: 1 × 3 × 4 = 12
Index 2: 1 × 2 × 4 = 8
Index 3: 1 × 2 × 3 = 6
```

## Algorithm: Prefix and Suffix Products

The optimized approach uses two passes.

### Pass 1: Prefix products

Store the product of all elements before each index
directly in the output array.

```text
Input:  [1, 2, 3, 4]
Prefix: [1, 1, 2, 6]
```

### Pass 2: Suffix products

Traverse the input from right to left while maintaining
a running suffix product.

Multiply each stored prefix by its corresponding suffix.

```text
Prefix: [1, 1, 2, 6]
Suffix: [24, 12, 4, 1]
Output: [24, 12, 8, 6]
```

This avoids allocating separate prefix and suffix arrays.

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(n) |
| Auxiliary space | O(1) |
| Output space | O(n) |
| Number of passes | 2 |

Auxiliary space excludes the output array.

The complexity assumes constant-time arithmetic. Python
integers can grow beyond fixed-width machine integers,
which can affect actual arithmetic costs.

## Implementations

### Python

File: `product_except_self.py`

Features:

- Type annotations
- Two-pass prefix and suffix algorithm
- Arbitrary-precision integer arithmetic
- No division
- Explicit input validation
- O(1) auxiliary space

Inputs containing fewer than two elements raise
`ValueError`.

### C

File: `product_except_self.c`

Features:

- C17 compilation with GCC
- Signed 64-bit integer storage
- No division
- Null pointer validation
- Integer overflow detection
- O(1) auxiliary space

The C implementation uses GCC/Clang's
`__builtin_mul_overflow` extension.

It returns `false` for invalid inputs or detected
overflow. The output may be partially modified
when a calculation fails.

Intermediate overflow may cause rejection even when
some final products could fit in a 64-bit integer.

## Project Structure

```text
Product-of-Array-Except-Self/
├── README.md
├── product_except_self.c
├── product_except_self.py
├── test_product_except_self.c
└── test_product_except_self.py
```

## Running the Python Implementation

From this project directory:

```bash
python product_except_self.py
```

Expected output:

```text
Input:  [1, 2, 3, 4]
Output: [24, 12, 8, 6]
```

## Running Python Tests

```bash
python -m unittest discover -s . -p "test_*.py" -v
```

## Compiling and Running C Tests

Using GCC:

```bash
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror \
    product_except_self.c \
    test_product_except_self.c \
    -o product_tests
```

Run on Windows PowerShell:

```powershell
.\product_tests.exe
```

## Test Coverage

| Test category | Python | C |
|---|---|---|
| Positive numbers | Pass | Pass |
| Negative numbers | Pass | Pass |
| Single zero | Pass | Pass |
| Multiple zeros | Pass | Pass |
| Two elements | Pass | Pass |
| Repeated elements | Pass | Pass |
| Empty input | Pass | Pass |
| Single element | Pass | Pass |
| Null pointers | Not applicable | Pass |
| Integer overflow detection | Not applicable | Pass |

Python has eight automated tests.

C has eight automated test groups, including
multiple invalid-input checks.

## Key Concepts

- Prefix products
- Suffix products
- Array traversal
- Space optimization
- Input validation
- Integer overflow detection
- Automated unit testing

## Language

- C
- Python

## Status

Implemented and tested in both languages.