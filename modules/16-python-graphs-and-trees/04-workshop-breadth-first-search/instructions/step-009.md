# Step 9

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-breadth-first-search/step-9) · [Completed code](../steps/step-009.py)

# Lesson

Now you need to identify when you've built a complete parentheses combination. A complete combination has a length equal to twice the number of pairs (since each pair contributes one opening and one closing parenthesis).

Inside your `while` loop, add an `if` statement to check if `len(current) == 2 * pairs`. When this condition is true, append `current` to the `result` list.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-breadth-first-search/68da6138d70960c197ec5ef1.md).
