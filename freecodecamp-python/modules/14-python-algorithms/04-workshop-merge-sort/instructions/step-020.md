# Step 20

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-merge-sort/step-20) · [Completed code](../steps/step-020.py)

# Lesson

Before testing the `merge_sort()` function, you need to create a base case that stops the function execution when the length of `array` is less than or equal to `1`.

This base case will stop the recursion call. Without it, the merge sort operation would continue to run even when the list has been sorted or has no elements in it.

Right after the function declaration, create an `if` statement with this condition: `len(array) <= 1`. Within the body of the `if` statement add a `return` statement to stop the execution of the function.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-merge-sort/6569b743630ee592a65a7e2f.md).
