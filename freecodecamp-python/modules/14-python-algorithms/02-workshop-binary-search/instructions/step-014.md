# Step 14

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-binary-search/step-14) · [Completed code](../steps/step-014.py)

# Lesson

Did you notice the second function call now has the values `3, 5, 4` in the list? That indicates the binary search is working as intended.

This is how it happened: The algorithm first checked `3` as the middle of the initial list. Since `4` is greater than `3`, the search shifted to the right half. It then examined `5` as the new middle. Because `4` is less than `5`, the search moved to the left, ultimately identifying `4` as the middle of the final range.

To test the function again, call it with `[1, 3, 5, 9, 14, 22], 10` and print the call right away. This is a situation in which the value will not be found.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-binary-search/684169b00a073c9b9f0a703c.md).
