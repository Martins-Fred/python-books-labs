# Step 24

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-shortest-path-algorithm/step-24) · [Completed code](../steps/step-024.py)

# Lesson

Now you'll use the `join()` method to combine the string representations of the node numbers into a single readable path.

The `join()` method takes an iterable (like your generator expression) and combines all elements into one string, placing the separator between each element. For example:

```py
numbers = ['1', '2', '3']
route = ' -> '.join(numbers) # route will be '1 -> 2 -> 3'
```

Create a variable called `path` and assign it the result of joining `string_path` using `' -> '` as the separator.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-shortest-path-algorithm/69046179fba35c03dec84fb6.md).
