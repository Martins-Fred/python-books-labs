# Step 35

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-35) · [Completed code](../steps/step-035.py)

# Lesson

As you learned in a previous lesson, a list comprehension can be used to create a list starting from an existing iterable:

```py
squares = [0, 1, 4, 9, 16, 25]

roots = [i ** 0.5 for i in squares]
print(roots) # [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
```

Each item in the `medications` list should be a string. In this step and the next one you'll write an expression to check that. Use the `and` operator to add another expression to the value of the `medications` key.

On the right side of the `and` operator, use the list comprehension syntax to create a list made by evaluating `isinstance(i, str)` for each `i` in `medications`.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-medical-data-validator/68511bdce9282edbef75ca48.md).
