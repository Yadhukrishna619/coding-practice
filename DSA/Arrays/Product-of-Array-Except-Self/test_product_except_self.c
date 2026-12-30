#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

bool product_except_self(
    const int64_t nums[],
    size_t n,
    int64_t result[]
);

static void check(
    const char *name,
    const int64_t input[],
    const int64_t expected[],
    size_t n
) {
    int64_t result[4] = {0};

    assert(n <= 4);
    assert(product_except_self(input, n, result));

    for (size_t i = 0; i < n; i++) {
        assert(result[i] == expected[i]);
    }

    printf("PASS: %s\n", name);
}

int main(void) {
    const int64_t positive[] = {1, 2, 3, 4};
    const int64_t positive_out[] = {24, 12, 8, 6};

    const int64_t negative[] = {-1, 2, -3, 4};
    const int64_t negative_out[] = {-24, 12, -8, 6};

    const int64_t one_zero[] = {1, 2, 0, 4};
    const int64_t one_zero_out[] = {0, 0, 8, 0};

    const int64_t two_zeros[] = {0, 2, 0, 4};
    const int64_t two_zeros_out[] = {0, 0, 0, 0};

    const int64_t pair[] = {3, 5};
    const int64_t pair_out[] = {5, 3};

    const int64_t repeated[] = {2, 2, 2, 2};
    const int64_t repeated_out[] = {8, 8, 8, 8};

    check("Positive numbers", positive, positive_out, 4);
    check("Negative numbers", negative, negative_out, 4);
    check("Single zero", one_zero, one_zero_out, 4);
    check("Multiple zeros", two_zeros, two_zeros_out, 4);
    check("Two elements", pair, pair_out, 2);
    check("Repeated elements", repeated, repeated_out, 4);

    int64_t result[4];

    assert(!product_except_self(NULL, 4, result));
    assert(!product_except_self(pair, 2, NULL));
    assert(!product_except_self(pair, 0, result));
    assert(!product_except_self(pair, 1, result));

    puts("PASS: Invalid input");

    const int64_t overflow[] = {INT64_MAX, 2, 3};

    assert(!product_except_self(overflow, 3, result));

    puts("PASS: Integer overflow");

    puts("\nAll 8 C test groups passed.");
    return 0;
}