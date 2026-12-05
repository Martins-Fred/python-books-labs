# Step 10

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-10) · [Completed code](../steps/step-010.py)

# Lesson

In this step, you will add a loop that will run once for each node in the graph. This loop will allow the algorithm to update distances and paths over multiple passes.

Create a `for` loop that runs `n` times. Use `_` as the loop variable since you don't need to use the iteration value.  

Inside the loop, you need to prepare for selecting the next node to process by creating two variables: 

- one to hold the smallest distance found so far in the current iteration  
- and another to store the index of the node that has this smallest distance.

Create variables `min_distance` and `current`, and set them to `INF` and `-1`, respectively.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/68760464eb9c2e79cc913fac.md).
