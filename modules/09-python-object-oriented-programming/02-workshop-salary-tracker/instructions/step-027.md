# Step 27

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-27) · [Completed code](../steps/step-027.py)

# Lesson

Now that the `level` setter is created, update `__init__` to use `self.level = level` instead of `self._level = level`. This delegates `level` assignment through the setter, and validation will be added to it in the next step.

Also, remove the `if not isinstance(level, str)` check from `__init__` since the setter will handle that validation in the next step.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/69b023541591abde576613db.md).
