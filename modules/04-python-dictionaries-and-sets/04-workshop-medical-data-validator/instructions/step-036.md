# Step 36

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-36) · [Completed code](../steps/step-036.py)

# Lesson

The `all` function returns `True` if all the elements from the iterable passed to it are truthy, and `False` otherwise:

```py
truthy = [1, 2, 3]
print(all(truthy)) # True

falsy = [0, 1, 2, 3]
print(all(falsy)) # False
```

Pass `[isinstance(i, str) for i in medications]` to `all` to check that every element in `medications` is a string.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/68516ab0ba81759b1ff864e3.md).
