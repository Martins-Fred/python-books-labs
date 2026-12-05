# Step 17

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-17) · [Completed code](../steps/step-017.py)

# Lesson

Before trying to update the distance to a neighbor, you need to verify that the neighbor is both reachable and unvisited. Then you'll calculate what the total distance would be to reach that neighbor through the current node.

Inside the `for` loop, add an `if` statement that checks:

- The `distance` is not equal to `INF` (meaning there's an edge between the nodes)
- The neighbor `node_no` has not been visited yet

Inside the `if` block, create a variable named `new_distance` and assign it the sum of `distances[current]` (the shortest distance to the current node) and `distance` (the distance from the current node to the neighbor).

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/68777816e95d4936f129819f.md).
