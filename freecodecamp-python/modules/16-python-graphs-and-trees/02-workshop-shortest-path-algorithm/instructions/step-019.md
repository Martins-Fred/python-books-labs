# Step 19

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-19) · [Completed code](../steps/step-019.py)

# Lesson

When you find a shorter path to a node, you also need to update the actual path taken to reach it.

Inside the same conditional block, update the `paths` list at the neighbor's index to reflect the new, shorter path.

You should update `paths[node_no]` to be the current path to the `current` node, with the `node_no` (the neighbor) added at the end.

Remember that using `+` to add elements to a list creates a new list.

Assign a new list to `paths[node_no]`. Do not modify `paths[current]`, because it must still describe the path to the current node, without the neighbor.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/687b3c7a3af0df59b363712e.md).
