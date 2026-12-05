# Step 16

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-16) · [Completed code](../steps/step-016.py)

# Lesson

The level used to instantiate an employee should be chosen among specific levels. You'll use `_base_salaries` to validate the level and set the right salary for the employee.

After your existing `if` statement, create another `if` that checks if `level` is not in `Employee._base_salaries`.

Inside the new `if` statement, raise a `ValueError` with the message `Invalid value '{level}' for 'level' attribute.`, where `{level}` should be replaced by the value of the `level` argument.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/68c7f7012a700243eff1cbc0.md).
