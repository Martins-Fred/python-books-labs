# Implement the Depth-First Search Algorithm

[Website](https://www.freecodecamp.org/learn/python-v9/lab-depth-first-search/lab-depth-first-search) · [Completed code](../solution.py)

# Lesson

In this lab, you will implement a graph traversal algorithm called <dfn>depth-first search</dfn>.

Whereas the <dfn>breadth-first search</dfn> searches incremental edge lengths away from the source node, <dfn>depth-first search</dfn> first goes down a path of edges as far as it can.

Once it reaches one end of a path, the search will backtrack to the last node with an unvisited edge path and continue searching.

Unlike breadth-first search, every time a node is visited, it doesn't visit all of its neighbors. Instead, it first visits one of its neighbors and continues down that path until there are no more nodes to be visited on that path.

To implement this algorithm, you'll want to use a stack (a data structure where the last element added is the first to be removed, following the <dfn>Last-In-First-Out</dfn> principle). In Python, you can implement a stack using a list, with `append()` to add an element and `pop()` to remove the last element. A stack is helpful in depth-first search algorithms because, as you add neighbors to the stack, you want to visit the most recently added neighbors first and remove them from the stack.

A simple output of this algorithm is a list of nodes which are reachable from a given node. Therefore, you'll also want to keep track of the nodes you visit.

**Objective**: Fulfill the user stories below and get all the tests to pass to complete the lab.

**User Stories:**

1. You should have a function named `dfs`.
1. The `dfs` function should take two arguments:
   - An adjacency matrix representing an undirected graph.
   - A node label, which is the numeric value of the node between `0` and `n - 1`, where `n` is the total number of nodes in the graph.
1. The `dfs` function should implement the depth-first search algorithm to output a list of all nodes reachable from the node passed to it.

## Code source

Published solution. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/lab-depth-first-search/68d275dd800f404d22a07564.md).
