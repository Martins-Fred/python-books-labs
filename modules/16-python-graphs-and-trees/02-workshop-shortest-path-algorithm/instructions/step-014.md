# Step 14

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-14) · [Completed code](../steps/step-014.py)

# Lesson

After the loop that finds the nearest unvisited node, you need to check whether a valid node was actually found.

If no such node exists, that means the remaining nodes are unreachable from the start node, and the algorithm should stop early.

On the same level as the nested `for` loop, add an `if` statement that checks if `current == -1` and breaks out of the loop if true.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/68760c4c2648e7832c5eef16.md).
