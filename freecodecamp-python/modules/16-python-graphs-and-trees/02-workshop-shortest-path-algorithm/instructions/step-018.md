# Step 18

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-18) · [Completed code](../steps/step-018.py)

# Lesson

Now that you've calculated the new possible distance to the neighbor, check if it's better than the one currently stored in the `distances` list. If it is, update the distance.

Inside the existing `if` block, add an `if` statement that checks if `new_distance` is less than `distances[node_no]`.

Inside this new conditional block, update `distances[node_no]` to store the `new_distance`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/687b3926419dec576850b814.md).
