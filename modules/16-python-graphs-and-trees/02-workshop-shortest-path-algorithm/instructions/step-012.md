# Step 12

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-12) · [Completed code](../steps/step-012.py)

# Lesson

You need to decide whether the current node is a better choice than the one you've already found (if any). To do this, you'll add a conditional statement inside the loop.

The condition should do two things:

- Check if the node has not been visited yet.
- Compare the known distance to the current `min_distance`.

Inside the inner `for` loop, add an `if` statement that checks whether `node_no` has not been visited **and** whether `distances[node_no]` is less than `min_distance`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/6876089f7a500b7c782e5b83.md).
