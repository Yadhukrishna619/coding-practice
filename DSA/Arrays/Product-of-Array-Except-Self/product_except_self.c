#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

bool product_except_self(
    const int64_t nums[],
    size_t n,
    int64_t result[]
) {
    if (nums == NULL || result == NULL || n < 2) {
        return false;
    }

    int64_t prefix = 1;

    // Pass 1: Store prefix products.
    for (size_t i = 0; i < n; i++) {
        result[i] = prefix;

        if (i + 1 < n &&
            __builtin_mul_overflow(prefix, nums[i], &prefix)) {
            return false;
        }
    }

    int64_t suffix = 1;

    // Pass 2: Multiply by suffix products.
    for (size_t i = n; i-- > 0;) {
        if (__builtin_mul_overflow(
                result[i], suffix, &result[i])) {
            return false;
        }

        if (i > 0 &&
            __builtin_mul_overflow(suffix, nums[i], &suffix)) {
            return false;
        }
    }

    return true;
}