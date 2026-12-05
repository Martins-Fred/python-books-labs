# Step 31

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-31) · [Completed code](../steps/step-031.py)

# Lesson

After the existing `if` statements, create another one to raise a `ValueError` when `new_level` is already the selected level.

Note that `_level` doesn't exist yet during initialization, so use `hasattr(self, '_level')` to check if it exists before comparing. This avoids an `AttributeError` when the object is first created.

For the message, use `'{level}' is already the selected level.`, where `{level}` should be replaced by the current level.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/68c9cab4b1118da59eecfc56.md).
