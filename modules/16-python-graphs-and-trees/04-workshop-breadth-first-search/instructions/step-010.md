# Step 10

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-breadth-first-search/step-10) · [Completed code](../steps/step-010.py)

# Lesson

If the current string isn't complete yet, you need to explore the next possible states. Add an `else` clause to your `if` statement.

Inside the `else` block, you'll handle adding opening parentheses. Add an `if` statement to check if `opens_used < pairs`. This ensures you don't use more opening parentheses than allowed.

If this condition is true, append a new tuple to the `queue`: `(current + '(', opens_used + 1, closes_used)`. This represents the state after adding an opening parenthesis.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-breadth-first-search/68da6138d70960c197ec5ef2.md).
