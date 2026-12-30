def maximum_subarray_sum(arr: list[int]) -> int:
    """
    Return the maximum sum of a nonempty contiguous subarray
    using Kadane's Algorithm.

    Time Complexity: O(n)
    Auxiliary Space Complexity: O(1)
    """

    if not arr:
        raise ValueError("Array must not be empty")

    current_sum = arr[0]
    maximum_sum = arr[0]

    for i in range(1, len(arr)):
        element = arr[i]
        extended_sum = current_sum + element

        current_sum = max(element, extended_sum)

        maximum_sum = max(maximum_sum, current_sum)

    return maximum_sum


def run_test(
    name: str,
    arr: list[int],
    expected: int
) -> bool:

    actual = maximum_subarray_sum(arr)

    if actual == expected:
        print(f"[PASS] {name} | Result: {actual}")
        return True

    print(
        f"[FAIL] {name} | "
        f"Expected: {expected} | Actual: {actual}"
    )

    return False


def main() -> int:
    tests = [
        ("Mixed elements", [-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ("All negative", [-8, -3, -6, -2, -5], -2),
        ("All positive", [1, 2, 3, 4, 5], 15),
        ("Single element", [7], 7),
        ("Single negative", [-9], -9),
        ("All zeros", [0, 0, 0], 0),
        ("Restart required", [-10, 5, 6, -2], 11),
        ("Large sum", [2000000000, 2000000000, -1], 4000000000),
    ]

    passed = 0
    total = len(tests)

    print("=== KADANE'S ALGORITHM TEST SUITE ===")
    print()

    for name, arr, expected in tests:
        passed += run_test(name, arr, expected)

    print(f"\nTests passed: {passed}/{total}")

    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())