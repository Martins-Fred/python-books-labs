# Step 8

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-8) · [Completed code](../steps/step-008.py)

# Lesson

In addition to tracking distances, you also need to keep track of the actual paths taken to reach each node.

You'll create a list where each entry stores the path taken to reach that node. Initially, each node's path will just contain itself.  

List comprehensions provide a concise way to create lists. For example:

```py
[x * 2 for x in range(3)]
```

Create a variable named `paths` and initialize it using a list comprehension that creates a list containing `[node_no]` for each `node_no` in `range(n)`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/686b78bc13d518e1267448e4.md).
