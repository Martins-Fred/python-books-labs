# Step 16

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-16) · [Completed code](../steps/step-016.py)

# Lesson

Now that you've selected and marked a node as visited, it's time to look at all of its neighbors to see if you can find shorter paths to them.

After the line `visited[current] = True`, add a `for` loop that iterates through `node_no` in `range(n)`.

Inside this loop, create a variable `distance` and set it to `matrix[current][node_no]`. This will give you the distance from the current node to the neighbor node.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/687775bed85144353d298665.md).
