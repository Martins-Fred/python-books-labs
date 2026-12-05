# Step 21

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-21) · [Completed code](../steps/step-021.py)

# Lesson

Now that the `name` setter is created, update `__init__` to use `self.name = name` instead of `self._name = name`. This delegates `name` assignment through the setter, and validation will be added to it in the next step.

Also, adjust the `if` condition to only check `level`, and update the `TypeError` message accordingly: `'level' attribute must be of type 'str'.`

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/69b014adbc624861e6ff3dd1.md).
