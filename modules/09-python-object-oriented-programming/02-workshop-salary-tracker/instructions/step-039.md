# Step 39

[Website](https://www.freecodecamp.org/learn/python-v9/workshop-salary-tracker/step-39) · [Completed code](../steps/step-039.py)

# Lesson

After your existing `if` statement, create another one for when the new salary is less than the base salary for the current level. Use `hasattr(self, '_level')` to avoid an `AttributeError` during initialization.

Inside the `if` statement, raise a `ValueError` with the message `Salary must be higher than minimum salary $`, followed by the base salary for the current level formatted to two decimal places, and a period.

## Code source

Following step's published seed. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/a496c1bb9d4e27a54ca69f544c613442c31ca912/curriculum/challenges/english/blocks/workshop-salary-tracker/68cab02fd80a91042c0165b8.md).
