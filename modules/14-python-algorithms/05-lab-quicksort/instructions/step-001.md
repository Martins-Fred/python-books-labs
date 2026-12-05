# Implement the Quicksort Algorithm

[Website](https://www.freecodecamp.org/learn/python-v9/lab-quicksort/implement-the-quicksort-algorithm) · [Completed code](../solution.py)

# Lesson

**Objective:** Fulfill the user stories below and get all the tests to pass to complete the lab.

**User Stories:**

1. You should define a function named `quick_sort` to implement the quicksort algorithm.

1. The `quick_sort` function should take a list of integers as input and return a new list of these integers in sorted order from least to greatest, without modifying the input list.

1. To implement the algorithm, you should:
   - Choose a pivot value from the elements of the input list (use the first or the last element of the list).
   - Partition the input list into three sublists: one with elements less than the pivot, one with elements equal to the pivot, and one with elements greater than the pivot.
   - Recursively call `quick_sort` to sort the sublists and concatenate the sorted sublists to produce the final sorted list.

**Note:** You should not import any modules or use the built-in `sorted()` function or the `sort()` method in your code.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lab-quicksort/681dbcca65bbda5f286dc0ca.md).
