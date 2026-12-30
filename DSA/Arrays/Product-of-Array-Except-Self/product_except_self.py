def product_except_self(nums: list[int]) -> list[int]:
    """
    Return the product of all other elements at each index.

    Time complexity: O(n)
    Auxiliary space: O(1), excluding the output array.
    Division is not used.
    """

    n = len(nums)

    if n < 2:
        raise ValueError("Input must contain at least two elements.")

    result = [1] * n

    # Pass 1: Store prefix products.
    prefix = 1

    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Pass 2: Multiply by suffix products.
    suffix = 1

    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


if __name__ == "__main__":
    nums = [1, 2, 3, 4]

    print("Input: ", nums)
    print("Output:", product_except_self(nums))
