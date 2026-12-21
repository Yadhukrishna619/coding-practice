
#include <stdio.h>

int main(void)
{
    float mark1, mark2, mark3;
    float average;

    printf("================================\n");
    printf("       STUDENT GRADE CALCULATOR\n");
    printf("================================\n");

    printf("Enter marks for Subject 1: ");
    if (scanf("%f", &mark1) != 1 || mark1 < 0 || mark1 > 100)
    {
        printf("Invalid mark! Enter a value between 0 and 100.\n");
        return 1;
    }

    printf("Enter marks for Subject 2: ");
    if (scanf("%f", &mark2) != 1 || mark2 < 0 || mark2 > 100)
    {
        printf("Invalid mark! Enter a value between 0 and 100.\n");
        return 1;
    }

    printf("Enter marks for Subject 3: ");
    if (scanf("%f", &mark3) != 1 || mark3 < 0 || mark3 > 100)
    {
        printf("Invalid mark! Enter a value between 0 and 100.\n");
        return 1;
    }

    average = (mark1 + mark2 + mark3) / 3.0f;

    printf("\n================================\n");
    printf("             RESULT\n");
    printf("================================\n");

    printf("Average Marks: %.2f\n", average);

    if (average >= 90)
        printf("Grade: A\n");
    else if (average >= 80)
        printf("Grade: B\n");
    else if (average >= 70)
        printf("Grade: C\n");
    else if (average >= 60)
        printf("Grade: D\n");
    else if (average >= 50)
        printf("Grade: E\n");
    else
        printf("Grade: F\n");

    printf("================================\n");

    return 0;
}
