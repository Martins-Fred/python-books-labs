# Step 4

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-binary-search/step-4) · [Completed code](../steps/step-004.py)

# Lesson

Now that you've defined the boundaries of your search, it's time to create the loop that will perform the binary search algorithm.

Binary search works by repeatedly narrowing down the search space. This process continues as long as there is a valid range of elements to check.

You can express this with a `while` loop that will continue as long as your `low` pointer is less than or equal to your `high` pointer.

If `low` ever becomes greater than `high`, it means the search space has become empty, and the `value` is not in the list.

Inside the `binary_search` function, create a `while` loop with a condition that checks if `low` is less than or equal to `high`. Inside the loop, add the `pass` keyword as a placeholder for now.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-binary-search/683ec95f2f8781355556ff7c.md).
