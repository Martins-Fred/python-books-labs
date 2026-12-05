# Step 5

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-breadth-first-search/step-5) · [Completed code](../steps/step-005.py)

# Lesson

For the breadth-first search approach, you'll use a queue to track different states as you build the parentheses combinations. Each state will be represented as a tuple containing three elements:

- The current string being built
- The number of opening parentheses used so far
- The number of closing parentheses used so far

Create a variable named `queue` and initialize it with a list containing one tuple: `('', 0, 0)`. This represents the starting state with an empty string and zero parentheses used.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-breadth-first-search/68da6138d70960c197ec5eef.md).
