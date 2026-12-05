# Step 23

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-23) · [Completed code](../steps/step-023.py)

# Lesson

Now that you've determined a node should be displayed, you need to format its path so it can be printed clearly. For this you will use a generator expression.

A generator expression is similar to a list comprehension, but instead of creating a list, it generates each value one at a time. It uses parentheses `()` instead of square brackets `[]`. For example:

```py
numbers = [1, 2, 3]
squared = (x**2 for x in numbers)  # Generator expression
```

Inside the loop after the `if` statement, create a variable called `string_path`. Assign it a generator expression that converts each node number in `paths[node_no]` to a string using `str()`. 

The generator expression should iterate over each node number `n` in `paths[node_no]`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/687b45e16f38ad5f4e4bd799.md).
