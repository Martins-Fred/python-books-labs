# Step 11

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-breadth-first-search/step-11) · [Completed code](../steps/step-011.py)

# Lesson

Now you need to handle adding closing parentheses. The key rule is that you can only add a closing parenthesis if it maintains balance, meaning there must be more opening parentheses used than closing parentheses.

Still within the `else` block, add a second `if` statement to check if `closes_used < opens_used`.

If this condition is true, append another new tuple to the `queue`: `(current + ')', opens_used, closes_used + 1)`. This represents the state after adding a closing parenthesis.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-breadth-first-search/68da6138d70960c197ec5ef3.md).
