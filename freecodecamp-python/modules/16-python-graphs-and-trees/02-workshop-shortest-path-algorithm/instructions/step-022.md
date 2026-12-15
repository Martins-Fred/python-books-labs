# Step 22

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-22) · [Completed code](../steps/step-022.py)

# Lesson

At this point, you only want to display results for nodes that are not the start node and are reachable from it.

Add a conditional that checks if `node_no` equals `start_node` **or** if `distances[node_no]` equals `INF`.

If either condition is true, use `continue` to skip to the next iteration of the loop.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/687b43c0e20d695e0b8cca5b.md).
