# Step 30

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-30) · [Completed code](../steps/step-030.py)

# Lesson

The new level cannot be set without checking if it's a valid level. After the `isinstance` check, create an `if` statement that raises a `ValueError` when `new_level` is not a key of `Employee._base_salaries`.

For the error message, use `Invalid value '{new_level}' for 'level' attribute.`, where `{new_level}` should be replaced by the argument passed to the setter.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/68c9c3aa714bc326e026b826.md).
