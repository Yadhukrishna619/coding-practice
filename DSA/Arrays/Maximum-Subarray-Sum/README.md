# Maximum Subarray Sum — Kadane's Algorithm

## Problem Statement

Given a non-empty array of integers, find the contiguous
subarray with the largest possible sum and return its sum.

The array may contain positive, negative, or zero values.

## Example

**Input:**

```text
[-2, 1, -3, 4, -1, 2, 1, -5, 4]
```

**Output:**

```text
6
```

**Explanation:**

The contiguous subarray `[4, -1, 2, 1]` has the maximum
sum of `6`.

## Approach — Kadane's Algorithm

Instead of calculating the sum of every possible subarray,
Kadane's Algorithm processes the array in a single pass.

Two variables are maintained:

- `current_sum`: Maximum subarray sum ending at the
  current element.
- `max_sum`: Maximum subarray sum encountered so far.

For each remaining element, the algorithm decides whether
to extend the previous subarray or start a new one.

```text
current_sum = max(element, current_sum + element)
max_sum = max(max_sum, current_sum)
```

Both variables are initialized using the first element
instead of zero. This ensures correct results when all
elements are negative.

### Algorithm

1. Initialize both sums using the first element.
2. Traverse the remaining elements.
3. Calculate the maximum sum ending at the current element.
4. Update the overall maximum sum if necessary.
5. Return the overall maximum sum.

## Complexity Analysis

| Complexity | Value |
| --- | --- |
| Best-case time | O(n) |
| Average-case time | O(n) |
| Worst-case time | O(n) |
| Auxiliary space | O(1)* |

*The auxiliary-space complexity assumes fixed-width
integer operations and excludes the input array.

The algorithm is linear because each element is processed
once without nested loops.

## Implementations

| Language | File |
| --- | --- |
| C | `maximum_subarray.c` |
| Python | `maximum_subarray.py` |

## How to Run

Open a terminal inside this directory.

### C

Compile using GCC:

```powershell
gcc -std=c17 -Wall -Wextra -Werror maximum_subarray.c -o maximum_subarray.exe
```

Execute:

```powershell
.\maximum_subarray.exe
```

The C implementation uses `long long` for the running
sums to support values beyond the typical 32-bit
signed integer range. Input must be non-empty and
intermediate sums must fit within the supported
`long long` range.

### Python

Requires Python 3.9 or later.

```powershell
python maximum_subarray.py
```

The implementation uses Python's built-in integer type
and does not require external packages.

## Test Coverage

Both implementations include the following test cases:

| Test case | Expected sum |
| --- | ---: |
| Mixed elements | 6 |
| All negative | -2 |
| All positive | 15 |
| Single element | 7 |
| Single negative | -9 |
| All zeros | 0 |
| Restart required | 11 |
| Large sum | 4000000000 |

The programs compare actual results with expected
results and return a non-zero exit code if a test fails.

The Python implementation also rejects empty input.

## Key Learning Outcomes

- Dynamic programming fundamentals.
- Contiguous subarray optimization.
- Handling negative numbers correctly.
- Reducing quadratic time complexity to linear time.
- Cross-language algorithm implementation.
- Edge-case testing and input validation.