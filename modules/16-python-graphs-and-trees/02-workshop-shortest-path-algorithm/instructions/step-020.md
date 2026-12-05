# Step 20

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-20) · [Completed code](../steps/step-020.py)

# Lesson

Once the algorithm has finished running, you need to decide which node(s) to display results for.

If a specific `target_node` was provided, you'll only show the distance and path to that node. Otherwise, you'll show results for all nodes.

After the outer `for _ in range(n):` loop ends, create a variable named `targets`. Use a conditional expression to assign it `[target_node]` if `target_node` is not `None`, otherwise assign it `range(n)`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/687b3ef0c2fe185b2abc4654.md).
