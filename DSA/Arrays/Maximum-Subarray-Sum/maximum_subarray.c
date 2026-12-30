#include <stdio.h>

long long maximumSubarraySum(const int arr[], int size)
{
    long long currentSum = arr[0];
    long long maximumSum = arr[0];

    for (int i = 1; i < size; i++)
    {
        long long extendedSum = currentSum + arr[i];

        if (arr[i] > extendedSum)
        {
            currentSum = arr[i];
        }
        else
        {
            currentSum = extendedSum;
        }

        if (currentSum > maximumSum)
        {
            maximumSum = currentSum;
        }
    }

    return maximumSum;
}

int runTest(
    const char *name,
    const int arr[],
    int size,
    long long expected
)
{
    long long actual = maximumSubarraySum(arr, size);

    if (actual == expected)
    {
        printf("[PASS] %s | Result: %lld\n", name, actual);
        return 1;
    }

    printf(
        "[FAIL] %s | Expected: %lld | Actual: %lld\n",
        name,
        expected,
        actual
    );

    return 0;
}

int main(void)
{
    int passed = 0;
    const int total = 8;

    int mixed[] = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
    int negative[] = {-8, -3, -6, -2, -5};
    int positive[] = {1, 2, 3, 4, 5};
    int single[] = {7};
    int singleNegative[] = {-9};
    int zeros[] = {0, 0, 0};
    int restart[] = {-10, 5, 6, -2};
    int large[] = {2000000000, 2000000000, -1};

    printf("=== KADANE'S ALGORITHM TEST SUITE ===\n\n");

    passed += runTest(
        "Mixed elements",
        mixed,
        sizeof(mixed) / sizeof(mixed[0]),
        6
    );

    passed += runTest(
        "All negative",
        negative,
        sizeof(negative) / sizeof(negative[0]),
        -2
    );

    passed += runTest(
        "All positive",
        positive,
        sizeof(positive) / sizeof(positive[0]),
        15
    );

    passed += runTest(
        "Single element",
        single,
        sizeof(single) / sizeof(single[0]),
        7
    );

    passed += runTest(
        "Single negative",
        singleNegative,
        sizeof(singleNegative) / sizeof(singleNegative[0]),
        -9
    );

    passed += runTest(
        "All zeros",
        zeros,
        sizeof(zeros) / sizeof(zeros[0]),
        0
    );

    passed += runTest(
        "Restart required",
        restart,
        sizeof(restart) / sizeof(restart[0]),
        11
    );

    passed += runTest(
        "Large sum",
        large,
        sizeof(large) / sizeof(large[0]),
        4000000000LL
    );

    printf("\nTests passed: %d/%d\n", passed, total);

    return passed == total ? 0 : 1;
}